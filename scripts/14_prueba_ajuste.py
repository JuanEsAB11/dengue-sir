"""Pruebas de scripts/13_ajuste_brote.py con casos SIMULADOS del tamaño del brote de 2024. Encargo 06, parte A. No lee los casos reales.

1. Cuentas: cada resultado se compara con otra forma de calcularlo.
2. Pares de zonas: 1971 casos en la media y 358 en la baja, cortados con la regla (scripts/09_elegir_brote.py). Se pide que el intervalo
   contenga el valor verdadero en al menos 90 % de los pares, diferencias falsas como máximo en 10 % y al revés como máximo en 5 %. Lo que no
   converge cuenta como fallo. El valor verdadero es el de la fecha de corte, como en scripts/12_corte_brote.py.
3. La prueba «90 % de las semanas dentro del rango»: cuántas veces rechaza un brote que sí es SIR y cuántas acepta uno de dos picos.

Uso: python scripts/14_prueba_ajuste.py [--piloto]      Salida: resultados/simulado/13_*
"""
import importlib
import json
import sys
import tempfile
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.stats import nbinom, poisson

m13 = importlib.import_module("13_ajuste_brote")
m12 = importlib.import_module("12_corte_brote")
from ajuste import PASOS_POR_SEMANA, UMBRAL, de_caja, desviacion
from sir import contagios_semanales, integrar

z07, z08, b09 = m13.z07, m13.z08, m13.b09
SALIDA, N, SEMILLA, PROCESOS = z07.SALIDA, m13.N_BASE, 2026, 4
CASOS = {"A": 1971, "B": 358}
MENOS = {"arranques": 10, "coinciden": 2}      # para ahorrar tiempo; el ajuste real hace los 50 de la regla. En el piloto dio lo mismo
DIAS_B = m12.DIAS_B
ESCENARIOS = [(d, a, b, sep, k) for k, seps in ((0.2, (0, 8)), (0.05, (8,))) for d in (23.0, 30.0, 40.0)
              for a, b in ((1.5, 1.5), (1.5, 1.8), (1.8, 1.5), (1 + 0.5 * d / DIAS_B, 1.5)) for sep in seps]
# Dos olas iguales de un SIR, separadas 10 o 18 semanas. La separación 0 es la comparación: una sola ola.
BONDAD = [(zona, k, sep) for zona in ("media", "baja") for k in (0.05, 0.2) for sep in (0, 10, 18)]


def negbin(mu, k, rng):
    return rng.negative_binomial(1 / k, 1 / (1 + k * mu))


# ---- 1. Cuentas

def cuentas():
    rng, r = np.random.default_rng(SEMILLA), {}
    x, _, _ = m12.brote(1.6, 28.0, m12.PICO_B)
    tramo = x[m12.PICO_B - 20:m12.PICO_B + 21]
    casos = negbin(tramo * 1971 / tramo.sum(), 0.1, rng).astype(np.int64)
    f = m13.ajustar_zona(casos, "media", np.random.default_rng(1))
    u, (m, s) = f["u"], z07.PREVIA["A"]
    p = de_caja(u)
    # Q con la verosimilitud de scipy y la población real, integrando en la escala de la zona
    n_real = 434_723.0
    e = integrar(p[0] * 7 / p[1], 7 / p[1], p[4] * n_real / N, n_real, len(casos), PASOS_POR_SEMANA)
    mu = p[2] * N / n_real * contagios_semanales(e)
    q = -2 * nbinom.logpmf(casos, 1 / p[3], 1 / (1 + p[3] * mu)).sum() + ((np.log(p[1]) - m) / s) ** 2
    r["Q con scipy y la población real"] = abs(q - f["Q"]) < 1e-6
    for modo, modulo in (("Re", z07), ("r", z08)):
        otros = [modulo.extremo(u, f["Q"], casos, "A", sg)[0] for sg in (-1, 1)]
        r[f"intervalo de {modo} igual al de los programas 07 y 08"] = np.allclose(otros, f[f"{modo}_95"], rtol=2e-3)
    fijo = {1: z07.u_dias(17.3)}
    g = m13.ajustar_zona(casos, "media", np.random.default_rng(1), fijos=fijo)
    # Nelder-Mead sin límites, en logaritmos, con la verosimilitud de ajuste.py
    nm = minimize(lambda v: desviacion([np.exp(v[0]), 17.3, *np.exp(v[1:])], casos, N), np.log([1.4, 0.03, 0.2, 500.0]), method="Nelder-Mead",
                  options={"maxiter": 8000, "maxfev": 8000, "xatol": 1e-8, "fatol": 1e-9})
    r["γ fijo igual a Nelder-Mead"] = abs(nm.fun + ((np.log(17.3) - m) / s) ** 2 - g["Q"]) < 1e-3 and abs(np.exp(nm.x[0]) / g["Re"] - 1) < 1e-3
    h = m13.ajustar_zona(casos, "media", np.random.default_rng(1), fijos={3: 0.0})
    mu = h["semanas"]["esperados"].to_numpy()
    r["Poisson igual a scipy"] = abs(-2 * poisson.logpmf(casos, mu).sum() + ((np.log(h["dias"]) - m) / s) ** 2 - h["Q"]) < 1e-6 and h["k"] == 0
    for modo in ("Re", "r"):      # el gradiente contra diferencias de Q
        th, d = m13.en_modo(modo, u) * 1.02, 1e-5
        num = [(m13.valor(modo, th + d * np.eye(5)[i], casos, "media")[0] - m13.valor(modo, th - d * np.eye(5)[i], casos, "media")[0]) / (2 * d) for i in range(5)]
        r[f"gradiente en modo {modo}"] = np.allclose(num, m13.valor(modo, th, casos, "media")[1], rtol=1e-3, atol=1e-2)
    s = m13.comparar(f, f, casos, casos, "media", "media")
    r["una zona contra sí misma no sube Q"] = max(abs(v) for v in s.values()) < 1e-3
    bueno = {"valido": True, "r": 0.2}
    tabla = [(7.0, 4.0, "se mantiene"), (7.0, 3.0, "No se puede saber"), (5.0, 4.0, "dudoso"), (5.0, 1.0, "No se pudieron distinguir")]
    r["tabla de la sección 4"] = all(x in m13.conclusion(bueno, {**bueno, "r": 0.1}, {"r": a, "Re": b})["conclusion"] for a, b, x in tabla) \
        and m13.conclusion(bueno, bueno, {"r": 5.0, "Re": 0})["velocidad"] == "indicio" \
        and "No se comparan" in m13.conclusion(bueno, {**bueno, "valido": False}, {"r": 9, "Re": 9})["conclusion"]
    r["de principio a fin, dos veces lo mismo"] = extremo_a_extremo()
    return {k: bool(v) for k, v in r.items()}


def extremo_a_extremo():
    """Corre --real y --apoyo con archivos inventados en una carpeta temporal, dos veces."""
    rng = np.random.default_rng(5)
    z = pd.DataFrame({q: negbin(CASOS[l] * 1.1 * x / x.sum(), 0.1, rng) for q, l, x in (
        ("media", "A", m12.brote(1.6, 28.0, m12.PICO_B + 8)[0]), ("baja", "B", m12.brote(1.5, DIAS_B, m12.PICO_B)[0]))}, index=m12.FECHAS)
    z.index.name = "semana_inicia"
    z["alta"] = 0
    salidas = []
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        z.to_csv(d / "casos_zona_semana.csv")
        b09.buscar(z.astype(float)).to_csv(d / "brotes_candidatos.csv", index=False)
        pd.DataFrame({"baja": 101870, "media": 434723, "alta": 513533}, index=pd.Index(range(2005, 2025), name="anio")).to_csv(d / "poblacion_zona.csv")
        for i in (1, 2):
            s = d / str(i)
            s.mkdir()
            salida, sys.stdout = sys.stdout, open(d / "pantalla.txt", "w", encoding="utf-8")
            try:
                m13.principal(d, s)
                m13.apoyo(d, s)
            finally:
                sys.stdout.close()
                sys.stdout = salida
            salidas.append({p.name: p.read_bytes() for p in s.iterdir() if p.suffix != ".png"})
            apoyo = pd.read_csv(s / "apoyo_2024.csv")
    return salidas[0] == salidas[1] and len(salidas[0]) == 5 and len(apoyo) == 8


# ---- 2. Pares del tamaño real

def un_par(t):
    e, s = t
    dias_a, re_a, re_b, sep, k = ESCENARIOS[e]
    rng = np.random.default_rng([SEMILLA, 14, e, s])
    series, estados = {}, {}
    for z, re, dias, pico in (("A", re_a, dias_a, m12.PICO_B + sep), ("B", re_b, DIAS_B, m12.PICO_B)):
        x, est, corre = m12.brote(re, dias, pico)
        series[z], estados[z] = negbin(1.1 * CASOS[z] * x / x.sum(), k, rng), (re, dias, est, corre)      # 1,1: lo que queda fuera del corte
    fila = {"escenario": e, "dias_A": dias_a, "Re_A": re_a, "Re_B": re_b, "semanas_A_despues": sep, "k": k, "par": s}
    b = b09.buscar(pd.DataFrame({"media": series["A"].astype(float), "baja": series["B"].astype(float)}, index=m12.FECHAS))
    b = b[b["elegido"]]
    fila["acepta_la_regla"] = len(b) == 1
    if not len(b):
        return fila
    i, j = m12.FECHAS.get_loc(b["inicio"].iloc[0]), m12.FECHAS.get_loc(b["fin"].iloc[0])
    f, c = {}, {}
    for n, (l, q) in enumerate((("A", "media"), ("B", "baja"))):
        c[l] = series[l][i:j + 1]
        f[l] = m13.ajustar_zona(c[l], q, np.random.default_rng([SEMILLA, 15, e, s, n]), **MENOS)
        re, r, _, _ = m12.verdad(*estados[l], i)
        for modo, v in (("Re", re), ("r", r)):
            lo, hi = f[l][f"{modo}_95"]
            fila |= {f"{modo}_{l}_inicio": v, f"{modo}_{l}_estimado": f[l][modo], f"{modo}_{l}_dentro": (lo is None or lo <= v) and (hi is None or v <= hi)}
        fila |= {f"casos_{l}": int(c[l].sum()), f"semanas_dentro_{l}": f[l]["dentro"], f"valido_{l}": f[l]["valido"], f"k_{l}_estimado": f[l]["k"],
                 f"autocorrelacion_{l}": f[l]["autocorrelacion"], f"borde_{l}": ",".join(f[l]["en_el_borde"])}
    sube = m13.comparar(f["A"], f["B"], c["A"], c["B"])
    return fila | {"semanas": j - i + 1, "sube_Re": sube["Re"], "sube_r": sube["r"], "converge": f["A"]["converge"] and f["B"]["converge"] and min(sube.values()) > -0.1,
                   "dif_Re": sube["Re"] > UMBRAL, "dif_r": sube["r"] > m13.LIMITE_R}


def resumir(p):
    filas = []
    for c, g in p.groupby(["escenario", "dias_A", "Re_A", "Re_B", "semanas_A_despues", "k"], sort=False):
        f, t = dict(zip(["escenario", "dias_A", "Re_A", "Re_B", "semanas_A_despues", "k"], c)), g[g["acepta_la_regla"]]
        ok = t["converge"].astype(bool)
        f |= {"pares": len(g), "acepta_la_regla": len(t), "no_convergen": int((~ok).sum()), "semanas_mediana": t["semanas"].median()}
        verdad = {"Re": (f["Re_A"], f["Re_B"]), "r": (7 / f["dias_A"] * (f["Re_A"] - 1), 7 / DIAS_B * (f["Re_B"] - 1))}
        for m, (a, b) in verdad.items():
            for l in "AB":
                f[f"cobertura_{m}_{l}_%"] = 100 * (t[f"{m}_{l}_dentro"].astype(bool) & ok).mean()
            d = t[f"dif_{m}"].astype(bool)
            if abs(a - b) < 1e-9:
                f[f"falsa_{m}_%"] = 100 * (d | ~ok).mean()
            else:
                bien = (t[f"{m}_A_estimado"] > t[f"{m}_B_estimado"]) == (a > b)
                f |= {f"detecta_{m}_%": 100 * (d & ok & bien).mean(), f"al_reves_{m}_%": 100 * ((d & ~bien) | ~ok).mean()}
        for l in "AB":
            f[f"valido_{l}_%"] = 100 * t[f"valido_{l}"].astype(bool).mean()
        filas.append(f)
    return pd.DataFrame(filas)


# ---- 3. ¿Distingue la prueba un brote de dos picos?

def una_bondad(t):
    e, s = t
    zona, k, sep = BONDAD[e]
    rng = np.random.default_rng([SEMILLA, 16, e, s])
    x = sum(m12.brote(1.8, DIAS_B, m12.PICO_B + d)[0] for d in (0, sep))
    centro = m12.PICO_B + sep // 2
    tramo = x[centro - 20:centro + 21]
    casos = negbin(CASOS["A" if zona == "media" else "B"] * tramo / tramo.sum(), k, rng)
    f = m13.ajustar_zona(casos, zona, np.random.default_rng([SEMILLA, 17, e, s]), con_intervalos=False, **MENOS)
    return {"caso": e, "zona": zona, "k": k, "semanas_entre_picos": sep, "serie": s, "converge": f["converge"], "dentro": f["dentro"], "acepta": f["dentro"] >= m13.DENTRO_MINIMO,
            "k_estimado": f["k"], "autocorrelacion": f["autocorrelacion"], "borde": ",".join(f["en_el_borde"])}


def tarea(t):
    return t[0], (un_par if t[0] == "par" else una_bondad)(t[1:])


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    piloto = "--piloto" in sys.argv
    n, prefijo = (2, "13_piloto_") if piloto else (100, "13_")
    inicio = time.perf_counter()
    c = cuentas()
    for k, v in c.items():
        print("PASA " if v else "FALLA", k, flush=True)
    tareas = [("par", e, s) for s in range(n) for e in range(len(ESCENARIOS))] + [("bondad", e, s) for s in range(n) for e in range(len(BONDAD))]
    t0, res = time.perf_counter(), {"par": [], "bondad": []}
    with Pool(PROCESOS) as pool:
        for i, (cual, f) in enumerate(pool.imap_unordered(tarea, tareas, chunksize=1), 1):
            res[cual].append(f)
            if i % 400 == 0:
                print(f"{i}/{len(tareas)}, {(time.perf_counter() - t0) / 60:.1f} min", flush=True)
    p = pd.DataFrame(res["par"]).sort_values(["escenario", "par"]).reset_index(drop=True)
    b = pd.DataFrame(res["bondad"]).sort_values(["caso", "serie"]).reset_index(drop=True)
    t = resumir(p)
    # Referencia de la autocorrelación: el 95 % de los brotes simulados que sí son una sola ola queda por debajo.
    una = p[p["acepta_la_regla"]]
    corte = {q: float(una[f"autocorrelacion_{l}"].quantile(0.95)) for q, l in (("media", "A"), ("baja", "B"))}
    b["autocorrelacion_alta"] = b["autocorrelacion"] > b["zona"].map(corte)
    g = b.groupby(["zona", "k", "semanas_entre_picos"]).agg(acepta=("acepta", "mean"), dentro=("dentro", "median"), k_estimado=("k_estimado", "median"),
                                                          autocorrelacion=("autocorrelacion", "median"), autocorrelacion_alta=("autocorrelacion_alta", "mean")).reset_index()
    for nombre, x in (("pares", p), ("pares_resumen", t), ("bondad", b), ("bondad_resumen", g)):
        x.to_csv(SALIDA / f"{prefijo}{nombre}.csv", index=False)
    col = [k for k in t if k.startswith("cobertura")]
    meta = {"simulado": True, "semilla": SEMILLA, "cuentas": c, "pares_por_caso": n, "pares_aceptados": len(una), "no_convergen": int((~una["converge"].astype(bool)).sum()),
            "cobertura_%": {k: round(float(100 * (una[f"{k}_dentro"].astype(bool) & una["converge"].astype(bool)).mean()), 1) for k in ("Re_A", "Re_B", "r_A", "r_B")},
            "casos_con_cobertura_menor_que_90": int((t[col] < 90).any(axis=1).sum()), "casos": len(t), "peor_cobertura_%": float(t[col].min().min()),
            **{f"peor_{k}_%": float(t[f"{k}_%"].max()) for k in ("falsa_Re", "falsa_r", "al_reves_Re", "al_reves_r")},
            "autocorrelacion_95%_de_una_ola": corte}
    (SALIDA / f"{prefijo}resumen.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    pd.set_option("display.width", 260, "display.max_columns", 40)
    print(t.round(2).to_string(index=False), "\n", g.round(2).to_string(index=False))
    print(json.dumps(meta, indent=1, ensure_ascii=False))
    print(f"Total: {(time.perf_counter() - inicio) / 60:.1f} min")


if __name__ == "__main__":
    main()
