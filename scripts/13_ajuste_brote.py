"""Ajusta el modelo de docs/MODELO.md al brote elegido, en las zonas baja y media, y las compara con docs/REGLA_DE_DECISION.md. Encargo 06.

Uso: python scripts/13_ajuste_brote.py --real      el ajuste principal (parte B)
     python scripts/13_ajuste_brote.py --apoyo     las comprobaciones de la sección 5 de la regla (parte C)
     Se puede agregar --entrada y --salida, para probarlo con casos inventados. Las pruebas están en scripts/14_prueba_ajuste.py.

Población. Los programas anteriores trabajan con 100 000 personas. Un SIR de N personas con I(0) y fracción rho da los mismos casos que uno de
100 000 con I(0) * 100 000/N y rho * N/100 000. Se ajusta en esa escala y se devuelven los valores de la zona real. La escala no cambia Re(0),
gamma, k, r ni Q. scripts/14_prueba_ajuste.py lo comprueba.

`modo`: «Re» si el primer parámetro es Re(0); «r» si es la velocidad. Los otros cuatro (T, rho, k, I(0)) van en la caja de 0 a 1 de ajuste.py.
"""
import argparse
import importlib
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.stats import nbinom, poisson

z11 = importlib.import_module("11_rangos_caldas")      # rangos de Caldas y versión rápida
b09 = importlib.import_module("09_elegir_brote")
rapido = importlib.import_module("rapido")
from ajuste import PASOS_POR_SEMANA, UMBRAL, a_caja, de_caja
from sir import contagios_semanales, integrar

RAIZ = Path(__file__).resolve().parents[1]
z07, z08 = z11.z07, z11.z08
N_BASE, SEMILLA, LIMITE_R = float(z07.N), 2026, z11.LIMITE_R
ARRANQUES, COINCIDEN, CERCA = 50, 5, 0.1               # sección 3 de la regla
DENTRO_MINIMO = 0.90
LETRA = {"media": "A", "baja": "B"}                    # las letras que usan 06 a 12 para la información previa
CAJA = list(z07.CAJA)
CAJA[4] = (0.0, float(a_caja([1.0, 17.0, 0.01, 0.1, 0.10 * N_BASE])[4]))      # hasta 10 % de la población (JuanEs, 2026-12-15)
z07.CAJA[4] = CAJA[4]
COLOR = {"baja": "#f47230", "media": "#257de0"}


# ---- ajuste de una zona

def valor(modo, th, casos, zona):
    """Q y su gradiente respecto a los cinco parámetros."""
    if modo == "Re":
        return rapido.qg(th, casos, LETRA[zona])
    q, g, h = rapido.qg_r(th[0], th[1:], casos, LETRA[zona])
    return q, np.r_[g, h]


def limites(modo):
    return [CAJA[0] if modo == "Re" else z08.R_CAJA] + CAJA[1:]


def minimizar(modo, casos, zona, th0, fijos=None):
    """Mínimo de Q con los parámetros de `fijos` ({índice: valor}) quietos."""
    fijos, th = fijos or {}, np.array(th0, dtype=float)
    for i, v in fijos.items():
        th[i] = v
    libres, caja = [i for i in range(5) if i not in fijos], limites(modo)

    def f(v):
        w = th.copy()
        w[libres] = v
        q, g = valor(modo, w, casos, zona)
        return q, g[libres]
    v, q = rapido.mini(f, th[libres], [caja[i] for i in libres])
    th[libres] = v
    return th, q


def minimizar_comun(modo, ta, tb, ca, cb, za, zb, fijos=None):
    """Mínimo de Q_a + Q_b con el primer parámetro igual en las dos zonas."""
    fijos, caja = fijos or {}, limites(modo)
    libres = [i for i in range(1, 5) if i not in fijos]
    n = len(libres)
    ta, tb = np.array(ta, dtype=float), np.array(tb, dtype=float)

    def f(v):
        a, b = ta.copy(), tb.copy()
        a[0] = b[0] = v[0]
        a[libres], b[libres] = v[1:1 + n], v[1 + n:]
        (qa, ga), (qb, gb) = valor(modo, a, ca, za), valor(modo, b, cb, zb)
        return qa + qb, np.r_[ga[0] + gb[0], ga[libres], gb[libres]]
    cotas = [caja[0]] + [caja[i] for i in libres] * 2
    return min(rapido.mini(f, np.r_[x, ta[libres], tb[libres]], cotas)[1] for x in (ta[0], (ta[0] + tb[0]) / 2, tb[0]))


def en_modo(modo, u):
    return np.r_[z08.velocidad(u), u[1:]] if modo == "r" else np.array(u, dtype=float)


def intervalo(modo, u, q, casos, zona, fijos=None):
    """Valores cuyo mínimo de Q sube 3,84 o menos. None si llega al borde. Devuelve también el menor Q que encontró."""
    th, caja, menor, extremos = en_modo(modo, u), limites(modo)[0], [q], []

    def sube(x, resto):
        t, v = minimizar(modo, casos, zona, np.r_[x, resto], {**(fijos or {}), 0: x})
        menor.append(v)
        return t[1:], v - q - UMBRAL
    for sentido in (-1, 1):
        dentro, resto, paso = th[0], th[1:], 0.02
        while True:
            fuera = float(np.clip(dentro + sentido * paso, *caja))
            r, s = sube(fuera, resto)
            if s > 0:
                x = brentq(lambda y: sube(y, resto)[1], dentro, fuera, xtol=1e-5) if abs(fuera - dentro) > 1e-9 else fuera
                break
            if fuera in caja:
                x = None
                break
            dentro, resto, paso = fuera, r, paso * 1.5
        extremos.append(x if x is None or modo == "r" else float(de_caja([x, *th[1:]])[0]))
    return extremos, min(menor)


def curva(re, dias, i0, semanas):
    """Contagios por semana y Re al empezar cada semana, con 100 000 personas."""
    e = integrar(re * 7 / dias, 7 / dias, i0, N_BASE, semanas, PASOS_POR_SEMANA)
    return contagios_semanales(e), re * e[:-1, 0] / N_BASE


def ajustar_zona(casos, zona, rng, arranques=ARRANQUES, coinciden=COINCIDEN, fijos=None, con_intervalos=True):
    casos = np.asarray(casos, dtype=np.int64)
    u0s = rng.random((arranques, 5))
    for j in (1, 4):
        u0s[:, j] = CAJA[j][0] + (CAJA[j][1] - CAJA[j][0]) * u0s[:, j]
    res = [minimizar("Re", casos, zona, u0, fijos) for u0 in u0s]
    u, q = min(res, key=lambda r: r[1])
    cerca = sum(r[1] < q + CERCA for r in res)
    re, dias, rho, k, i0 = de_caja(u)
    x, re_t = curva(re, dias, i0, len(casos))
    mu = rho * x
    ley = nbinom(1 / k, 1 / (1 + k * mu)) if k > 1e-8 else poisson(mu)
    bajo, alto = ley.ppf(0.025), ley.ppf(0.975)
    res_p = (casos - mu) / np.sqrt(mu + k * mu ** 2)
    borde = [n for i, n in enumerate(("Re", "T", "rho", "k", "I0")) if i not in (fijos or {})
             and (u[i] < CAJA[i][0] + 1e-4 and n != "k" or u[i] > CAJA[i][1] - 1e-4)]
    f = {"u": u, "Q": q, "coinciden": int(cerca), "Re": re, "dias": dias, "rho": rho, "k": k, "I0": i0, "r": float(z08.velocidad(u)),
         "en_el_borde": borde, "dentro": float(((casos >= bajo) & (casos <= alto)).mean()),
         "autocorrelacion": float(np.corrcoef(res_p[:-1], res_p[1:])[0, 1]),
         "semanas": pd.DataFrame({"casos": casos, "esperados": mu, "bajo": bajo, "alto": alto, "residuo": res_p, "Re_t": re_t})}
    menor = q
    if con_intervalos:
        for modo in ("Re", "r"):
            f[f"{modo}_95"], m = intervalo(modo, u, q, casos, zona, fijos)
            menor = min(menor, m)
    f["converge"] = bool(cerca >= coinciden and menor > q - CERCA)
    f["valido"] = bool(f["converge"] and not borde and f["dentro"] >= DENTRO_MINIMO)
    return f


def comparar(fa, fb, ca, cb, za="media", zb="baja", fijos=None, modos=("Re", "r")):
    """Cuánto sube la suma de Q al obligar a las dos zonas a tener el mismo valor."""
    return {m: minimizar_comun(m, en_modo(m, fa["u"]), en_modo(m, fb["u"]), np.asarray(ca), np.asarray(cb), za, zb, fijos) - fa["Q"] - fb["Q"] for m in modos}


def conclusion(fa, fb, sube):
    """Tabla de la sección 4 de la regla. Solo se concluye si los dos ajustes son válidos."""
    r, re = sube["r"] > LIMITE_R, sube["Re"] > UMBRAL
    mas = "media" if fa["r"] > fb["r"] else "baja"
    frase = {(True, True): f"El brote creció más rápido en la zona {mas}, y la diferencia se mantiene al incluir la duda sobre γ",
             (True, False): f"Creció más rápido en la zona {mas}. No se puede saber si por más transmisión o por un tiempo más corto entre contagios",
             (False, True): "Resultado dudoso, que depende de la información previa",
             (False, False): "No se pudieron distinguir las zonas. No quiere decir que transmitan igual"}[r, re]
    if not (fa["valido"] and fb["valido"]):
        frase = "No se comparan las zonas: " + " y ".join(f"el ajuste de la zona {z} no es válido" for z, f in (("media", fa), ("baja", fb)) if not f["valido"])
    return {"velocidad": "diferencia" if r else "indicio" if sube["r"] > UMBRAL else "sin diferencia", "Re": "diferencia" if re else "sin diferencia",
            "sube_Q_velocidad": sube["r"], "sube_Q_Re": sube["Re"], "conclusion": frase}


# ---- casos y resultados

def leer(entrada):
    """Casos de las zonas desde el inicio hasta el fin del brote elegido."""
    z = pd.read_csv(entrada / "casos_zona_semana.csv", index_col=0, parse_dates=True).astype(float)
    b = pd.read_csv(entrada / "brotes_candidatos.csv", parse_dates=["inicio", "pico", "fin"])
    b = b[b["elegido"]].iloc[0]
    n = pd.read_csv(entrada / "poblacion_zona.csv", index_col=0).loc[b["pico"].year]
    return z, b, {q: float(n[q]) for q in LETRA}


def real(f, N):
    """Valores en la escala de la zona, sin las tablas internas."""
    return {"Re0": f["Re"], "Re0_95": f.get("Re_95"), "r_por_semana": f["r"], "r_95": f.get("r_95"), "dias_entre_contagios": f["dias"],
            "fraccion_efectiva_rho": f["rho"] * N_BASE / N, "k": f["k"], "I0": f["I0"] * N / N_BASE, "Q": f["Q"],
            "arranques_que_coinciden": f["coinciden"], "converge": f["converge"], "parametros_en_el_borde": f["en_el_borde"],
            "semanas_dentro_del_rango": f["dentro"], "autocorrelacion_de_residuos": f["autocorrelacion"], "ajuste_valido": f["valido"]}


def figura(ajustes, fechas, ruta):
    fig, ejes = plt.subplots(2, 2, figsize=(11, 6), sharex=True, gridspec_kw={"height_ratios": [3, 1.2]})
    for (z, f), (ax, rx) in zip(ajustes.items(), ejes.T):
        s = f["semanas"]
        ax.fill_between(fechas, s["bajo"], s["alto"], color=COLOR[z], alpha=0.18, lw=0, label="rango del 95 % del modelo")
        ax.plot(fechas, s["esperados"], color=COLOR[z], lw=2, label="modelo")
        ax.plot(fechas, s["casos"], "o", color="#191919", ms=4, label="casos notificados")
        ax.set_title(f"Zona {z}", loc="left", fontsize=10, color="#191919")
        ax.set_ylabel("casos por semana", fontsize=9, color="#666666")
        ax.set_ylim(bottom=0)
        ax.legend(frameon=False, fontsize=8, loc="upper left")
        rx.vlines(fechas, 0, s["residuo"], color=COLOR[z], lw=2)
        rx.axhline(0, color="#191919", lw=0.8)
        rx.set_ylabel("residuo\n(desv. estándar)", fontsize=9, color="#666666")
        rx.set_xlabel("semana de inicio de síntomas", fontsize=9, color="#666666")
        for e in (ax, rx):
            e.grid(True, axis="y", color="#e6e6e6", lw=0.6)
            e.tick_params(colors="#666666", length=0, labelsize=8)
            for lado in e.spines.values():
                lado.set_visible(False)
    fig.autofmt_xdate(rotation=30)
    fig.tight_layout()
    fig.savefig(ruta, dpi=160)
    plt.close(fig)


def guardar(ruta, x):
    ruta.write_text(json.dumps(x, indent=2, ensure_ascii=False, default=lambda o: o.item()), encoding="utf-8")


def principal(entrada, salida):
    z, b, N = leer(entrada)
    tramo = z.loc[b["inicio"]:b["fin"]]
    casos = {q: tramo[q].to_numpy(dtype=np.int64) for q in LETRA}
    f = {q: ajustar_zona(casos[q], q, np.random.default_rng([SEMILLA, i])) for i, q in enumerate(LETRA)}
    guardar(salida / "ajuste_2024.json", {"inicio": str(b["inicio"].date()), "fin": str(b["fin"].date()), "semanas": len(tramo),
                                          "zonas": {q: {"poblacion": N[q], "casos": int(casos[q].sum()), **real(f[q], N[q])} for q in LETRA}})
    pd.concat([f[q]["semanas"].assign(zona=q, semana_inicia=tramo.index) for q in LETRA]).to_csv(salida / "ajuste_2024_semanas.csv", index=False)
    figura(f, tramo.index, salida / "ajuste_2024.png")
    c = conclusion(f["media"], f["baja"], comparar(f["media"], f["baja"], casos["media"], casos["baja"]))
    guardar(salida / "comparacion_2024.json", c)
    print(json.dumps({"ajuste": {q: real(f[q], N[q]) for q in LETRA}, "comparacion": c}, indent=1, ensure_ascii=False, default=lambda o: o.item()))


def apoyo(entrada, salida):
    """Sección 5 de la regla. Ninguna cambia el resultado principal."""
    z, b, N = leer(entrada)
    suave, pico, filas = b09.suavizar(z["baja"] + z["media"]).to_numpy(), z.index.get_loc(b["pico"]), []

    def variante(nombre, desde, hasta, fijos=None, modos=("Re", "r")):
        casos = {q: z[q].iloc[desde:hasta + 1].to_numpy(dtype=np.int64) for q in LETRA}
        f = {q: ajustar_zona(casos[q], q, np.random.default_rng([SEMILLA, i]), fijos=fijos) for i, q in enumerate(LETRA)}
        s = comparar(f["media"], f["baja"], casos["media"], casos["baja"], fijos=fijos, modos=modos)
        fila = {"variante": nombre, "inicio": z.index[desde].date(), "fin": z.index[hasta].date()}
        for q in LETRA:
            fila |= {f"{k}_{q}": f[q][k] for k in ("Re", "r", "dias", "k", "dentro", "valido", "converge")}
            fila |= {f"{k}_{e}_{q}": v for k in ("Re", "r") for e, v in zip(("bajo", "alto"), f[q][f"{k}_95"])}
        fila |= {f"sube_Q_{m}": s[m] for m in modos}
        lo, hi = sorted((f["media"]["Re"], f["baja"]["Re"]))
        fila["punto_de_quiebre"] = (hi - 1) / (lo - 1) if fijos and 1 in fijos and lo > 1 else np.nan
        filas.append(fila)
        return f
    i, j = z.index.get_loc(b["inicio"]), z.index.get_loc(b["fin"])
    f = variante("principal", i, j)
    for fraccion in (0.10, 0.30):
        (a, _), (c, _) = b09.extremos(suave, pico, fraccion)
        if a is None or c is None:
            filas.append({"variante": f"corte en el {100 * fraccion:.0f} %", "nota": "la serie se corta antes"})
        else:
            variante(f"corte en el {100 * fraccion:.0f} %", a, c)
    variante("Poisson", i, j, {3: 0.0})
    for d in (12.0, 17.3, 23.0, 30.0):
        variante(f"γ común, {d:g} días", i, j, {1: z07.u_dias(d)}, modos=("Re",))
    t = pd.DataFrame(filas)
    t.to_csv(salida / "apoyo_2024.csv", index=False)
    r0 = pd.DataFrame([{"zona": q, "inmunidad_previa_%": p, "R0": f[q]["Re"] / (1 - p / 100), "R0_bajo": f[q]["Re_95"][0] and f[q]["Re_95"][0] / (1 - p / 100),
                        "R0_alto": f[q]["Re_95"][1] and f[q]["Re_95"][1] / (1 - p / 100)} for q in LETRA for p in (0, 30, 50)])
    r0.to_csv(salida / "r0_escenarios_2024.csv", index=False)
    pd.set_option("display.width", 250, "display.max_columns", 40)
    print(t.round(3).to_string(index=False), "\n", r0.round(2).to_string(index=False))


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    p = argparse.ArgumentParser()
    g = p.add_mutually_exclusive_group(required=True)
    g.add_argument("--real", action="store_true")
    g.add_argument("--apoyo", action="store_true")
    p.add_argument("--entrada", type=Path, default=RAIZ / "resultados")
    p.add_argument("--salida", type=Path, default=RAIZ / "resultados")
    a = p.parse_args()
    (principal if a.real else apoyo)(a.entrada, a.salida)


if __name__ == "__main__":
    main()
