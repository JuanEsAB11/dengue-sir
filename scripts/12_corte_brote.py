"""¿Sirven los ajustes si el brote se corta en el 20 % del pico y las zonas no van a la vez? Encargo 05, parte B, punto 4.

Todo es simulado. Cada par de zonas se simula con el brote entero, se corta con scripts/09_elegir_brote.py (la misma regla que se usará
con los casos reales) y se ajusta lo que queda. Zonas, información previa y tiempos verdaderos: los de scripts/11_rangos_caldas.py.

El valor verdadero es el de la fecha de corte, porque Re(0) es el número efectivo en la primera semana usada. Si en esa fecha quedan
S susceptibles y hay I infectados, con f = (S + I)/N la curva que sigue es la de un SIR con Re = R0 f, rho f e I/f (docs/MODELO.md,
ecuación 5), y la velocidad es gamma (R0 f - 1). `comprobar()` lo verifica.

Definiciones, escritas antes de ver los resultados:
- Solo cuentan los pares que la regla acepta; se informa cuántos son.
- Criterio del encargo: el intervalo del 95 % contiene el valor verdadero en al menos 90 % de los pares. No converger es fallar.
- Además, sin criterio aprobado: cuántas veces se declara una diferencia si las zonas transmiten igual y solo están desfasadas.
Se prueban dos límites para los infectados iniciales: 1000 (el del encargo 03) y 10 % de la población.

Uso: python scripts/12_corte_brote.py [--piloto]      Salida: resultados/simulado/12_*
"""
import importlib
import json
import sys
import time
from functools import lru_cache
from multiprocessing import Pool

import numpy as np
import pandas as pd

z11 = importlib.import_module("11_rangos_caldas")      # fija los rangos de Caldas y la versión rápida en 06, 07 y 08
b09 = importlib.import_module("09_elegir_brote")
from ajuste import PASOS_POR_SEMANA, UMBRAL, a_caja, de_caja
from sir import contagios_semanales, integrar

z06, z07, z08 = z11.z06, z11.z07, z11.z08
SEMILLA, N, K, DIAS_B, ARRANQUES = z07.SEMILLA, z07.N, z06.K, z06.DIAS_B, z07.ARRANQUES
I0, LARGO, PICO_B, PROCESOS = 0.1, 700, 250, 4      # I0 pequeño: el brote entero empieza mucho antes del corte
LIMITES_I0 = {"10 % de N": 0.10 * N, "1000": 1000.0}
ESCENARIOS = [(d, a, b, sep, n) for d in (23.0, 30.0, 40.0)
              for a, b in ((1.5, 1.5), (1.5, 1.8), (1.8, 1.5), (1 + 0.5 * d / DIAS_B, 1.5))
              for sep in (-10, 0, 10) for n in (200, 500)]      # sep: semanas que el pico de A va después del de B
FECHAS = pd.date_range("2005-01-02", periods=LARGO, freq="7D")


@lru_cache(maxsize=200)      # son pocas curvas distintas
def brote(re0, dias, pico):
    """Contagios por semana y estados, con el pico en la semana `pico`."""
    g = 7 / dias
    e = integrar(re0 * g, g, I0, N, LARGO, PASOS_POR_SEMANA)
    x = contagios_semanales(e)
    corre = pico - int(x.argmax())
    sale = np.zeros(LARGO)
    if corre >= 0:
        sale[corre:] = x[:LARGO - corre]
    else:
        sale[:corre] = x[-corre:]
    return sale, e, corre


def verdad(re0, dias, e, corre, semana):
    """Re, velocidad, infectados y fracción f al empezar `semana`."""
    S, I, _ = e[semana - corre]
    f = (S + I) / N
    return re0 * f, 7 / dias * (re0 * f - 1), I / f, f


def comprobar():
    """El tramo cortado es la curva de un SIR que empieza en la fecha de corte con los valores de `verdad`."""
    x, e, corre = brote(1.8, 30.0, PICO_B)
    s = PICO_B - 15
    re, _, i, f = verdad(1.8, 30.0, e, corre, s)
    y = f * z06.contagios_semanales_rapido(re * 7 / 30, 7 / 30, i, N, 60, PASOS_POR_SEMANA)
    return float(np.abs(y / x[s:s + 60] - 1).max())


def un_par(tarea):
    limite, e, s = tarea
    dias_a, re_a, re_b, sep, esperados = ESCENARIOS[e]
    z07.CAJA[4] = (0.0, float(a_caja([1.0, 17.0, 0.01, 0.1, LIMITES_I0[limite]])[4]))
    rng = np.random.default_rng([SEMILLA, 12, e, s])
    series, estados = {}, {}
    for z, re, dias, pico in (("A", re_a, dias_a, PICO_B + sep), ("B", re_b, DIAS_B, PICO_B)):
        x, est, corre = brote(re, dias, pico)
        mu = esperados * x / x.sum()
        series[z], estados[z] = rng.negative_binomial(1 / K, 1 / (1 + K * mu)), (re, dias, est, corre)
    fila = {"limite_I0": limite, "escenario": e, "dias_A": dias_a, "Re_A": re_a, "Re_B": re_b, "semanas_A_despues": sep,
            "casos_esperados": esperados, "par": s}
    brotes = b09.buscar(pd.DataFrame({"media": series["A"].astype(float), "baja": series["B"].astype(float)}, index=FECHAS))
    el = brotes[brotes["elegido"]]
    fila["acepta_la_regla"] = len(el) == 1
    if not len(el):
        return fila | {"razon": brotes["razones_para_quedar_fuera"].iloc[0]}
    desde, hasta = FECHAS.get_loc(el["inicio"].iloc[0]), FECHAS.get_loc(el["fin"].iloc[0])
    fila |= {"semanas": hasta - desde + 1}
    rng = np.random.default_rng([SEMILLA, 13, e, s])
    datos, ajustes, buenos = {}, {}, True
    for z in "AB":
        casos = datos[z] = series[z][desde:hasta + 1]
        re, r, i, _ = verdad(*estados[z], desde)
        u0s = rng.random((ARRANQUES, 5))
        for j in (1, 4):
            u0s[:, j] = z07.CAJA[j][0] + (z07.CAJA[j][1] - z07.CAJA[j][0]) * u0s[:, j]
        res = [z07.ajuste_libre(u0, casos, z) for u0 in u0s]
        u, d = min(res, key=lambda q: q[1])
        ajustes[z] = u, d
        d_re = z07.ajuste_re_fijo(float(a_caja([re, 17.0, 0.01, 0.1, 10.0])[0]), u[1:], casos, z)[1]
        d_r = z08.ajuste_r_fija(r, u[1:], casos, z)[1]
        buenos &= sum(q[1] < d + 0.1 for q in res) >= 2 and min(d_re, d_r) > d - 0.1
        p = de_caja(u)
        fila |= {f"casos_{z}": int(casos.sum()), f"Re_{z}_inicio": re, f"r_{z}_inicio": r, f"I_{z}_inicio": i, f"Re_{z}_estimado": p[0],
                 f"r_{z}_estimada": z08.velocidad(u), f"I_{z}_estimado": p[4], f"Re_{z}_dentro": d_re - d <= UMBRAL, f"r_{z}_dentro": d_r - d <= UMBRAL,
                 f"I_{z}_en_el_limite": u[4] > z07.CAJA[4][1] - 1e-4}
    (ua, da), (ub, db) = ajustes["A"], ajustes["B"]
    sube_re = z07.ajuste_comun(ua, ub, datos["A"], datos["B"]) - da - db
    sube_r = z08.ajuste_r_comun(ua, ub, datos["A"], datos["B"]) - da - db
    return fila | {"aumento_Re": sube_re, "aumento_r": sube_r, "converge": bool(buenos and min(sube_re, sube_r) > -0.1),
                   "dif_Re": bool(sube_re > UMBRAL), "dif_r": bool(sube_r > z11.LIMITE_R)}


def resumir(p):
    filas = []
    claves = ["limite_I0", "escenario", "dias_A", "Re_A", "Re_B", "semanas_A_despues", "casos_esperados"]
    for c, g in p.groupby(claves, sort=False):
        f, t = dict(zip(claves, c)), g[g["acepta_la_regla"]]
        f |= {"pares": len(g), "acepta_la_regla_%": 100 * g["acepta_la_regla"].mean()}
        if len(t):
            ok = t["converge"].astype(bool)
            f |= {"no_convergen": int((~ok).sum()), "semanas_mediana": t["semanas"].median()}
            for q in ("Re", "r"):
                f |= {f"{q}_A_inicio": t[f"{q}_A_inicio"].median(), f"{q}_B_inicio": t[f"{q}_B_inicio"].median()}
                for z in "AB":
                    f[f"{q}_{z}_estimado"] = t.loc[ok, f"{q}_{z}_" + ("estimado" if q == "Re" else "estimada")].median()
                    f[f"cobertura_{q}_{z}_%"] = 100 * (t[f"{q}_{z}_dentro"].astype(bool) & ok).mean()
                f[f"declara_diferencia_{q}_%"] = 100 * (t[f"dif_{q}"].astype(bool) & ok).mean()
            f["I_en_el_limite_%"] = 100 * (t["I_A_en_el_limite"].astype(bool) | t["I_B_en_el_limite"].astype(bool)).mean()
        filas.append(f)
    return pd.DataFrame(filas)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    piloto = "--piloto" in sys.argv
    n, viejo, prefijo = (4, 2, "12_piloto_") if piloto else (100, 20, "12_")
    dif = comprobar()
    print(f"Comprobación del corte: diferencia relativa máxima {dif:.1e}", flush=True)
    assert dif < 1e-6
    tareas = [(lim, e, s) for lim, m in (("10 % de N", n), ("1000", viejo)) for s in range(m) for e in range(len(ESCENARIOS))]
    inicio, filas = time.perf_counter(), []
    with Pool(PROCESOS) as pool:
        for i, f in enumerate(pool.imap_unordered(un_par, tareas, chunksize=1), 1):
            filas.append(f)
            if i % 600 == 0:
                print(f"{i}/{len(tareas)}, {(time.perf_counter() - inicio) / 60:.1f} min", flush=True)
    p = pd.DataFrame(filas).sort_values(["limite_I0", "escenario", "par"]).reset_index(drop=True)
    t = resumir(p)
    p.to_csv(z07.SALIDA / f"{prefijo}pares.csv", index=False)
    t.to_csv(z07.SALIDA / f"{prefijo}resumen.csv", index=False)
    a = p[p["acepta_la_regla"]]
    meta = {"simulado": True, "semilla": SEMILLA, "pares_por_caso": n, "pares_por_caso_con_limite_1000": viejo, "diferencia_al_comprobar_el_corte": dif}
    for lim, g in a.groupby("limite_I0"):
        ok = g["converge"].astype(bool)
        meta[f"I0 hasta {lim}"] = {"pares_aceptados": len(g), "no_convergen": int((~ok).sum())} | {
            f"cobertura_{q}_{z}_%": round(float(100 * (g[f"{q}_{z}_dentro"].astype(bool) & ok).mean()), 1) for q in ("Re", "r") for z in "AB"}
    (z07.SALIDA / f"{prefijo}resumen.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(meta, indent=1, ensure_ascii=False))
    print(f"Total: {(time.perf_counter() - inicio) / 60:.1f} min")


if __name__ == "__main__":
    main()
