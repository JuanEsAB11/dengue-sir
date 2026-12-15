"""Cuántos casos hacen falta, y qué pasa si el modelo se equivoca. Encargo 03, pasos 4 a 6.

Todo es simulado. Uso:
    python scripts/05_tamano_brote.py             corrida completa (100 series por combinación)
    python scripts/05_tamano_brote.py --piloto    4 series por combinación, en 05_piloto_*
Salida: resultados/simulado/05_*

Definiciones, escritas antes de ver los resultados:
- Converge: al menos 2 de 5 arranques quedan a menos de 0,1 (en -2 log L) del mejor, y el ajuste con
  Re(0) fijo en el valor verdadero no es mejor que el ajuste libre.
- Una serie que no converge cuenta como fallo en «error menor de 20 %» y en «el intervalo contiene el
  valor verdadero». El sesgo de la mediana se calcula con las que convergen.
- El intervalo del 95 % contiene el valor verdadero si fijar Re(0) en él aumenta -2 log L menos de 3,84.
"""
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from ajuste import NOMBRES, PASOS_POR_SEMANA, UMBRAL, a_caja, ajustar, de_caja
from sir import contagios_semanales_rapido

SALIDA = Path(__file__).resolve().parents[1] / "resultados" / "simulado"
SEMILLA, N, SEMANAS, ARRANQUES, PROCESOS = 2026, 100_000, 52, 5, 6
DIAS, I0 = 5.0, 10.0
TAMANOS = [2000, 1000, 500, 250, 100, 50]
BROTE_MINIMO = 1000     # contagios; en los brotes con azar, menos que esto es que se apagó solo
CRITERIOS = {"converge_%": (95, ">="), "sesgo_mediana_%": (5, "abs<="), "error_menor_20_%": (90, ">="),
             "intervalo_acierta_%": (90, ">=")}

# (grupo, casos esperados, k, Re verdadero, contagios con azar, análisis). None es gamma libre.
ESCENARIOS = [("tamaño", c, k, 1.5, False, (5.0, None)) for k in (0.0, 0.2) for c in TAMANOS]
ESCENARIOS[TAMANOS.index(500) + len(TAMANOS)] = ("tamaño", 500, 0.2, 1.5, False, (5.0, None, 4.0, 7.0, 14.0))
ESCENARIOS += [("Re verdadero", 500, 0.2, 1.2, False, (5.0, None)), ("Re verdadero", 500, 0.2, 2.0, False, (5.0, None)),
               ("contagios con azar", 500, 0.2, 1.5, True, (5.0, None))]


def brote_con_azar(re0, rng):
    """SIR con azar en cada contagio y recuperación (algoritmo de Gillespie, exacto). Contagios por semana."""
    gamma = 7 / DIAS
    b = re0 * gamma / N
    S, I, t = N - int(I0), int(I0), 0.0
    x = np.zeros(SEMANAS)
    while I > 0:
        e, v = rng.standard_exponential(4096).tolist(), rng.random(4096).tolist()
        for j in range(4096):
            contagio = b * S * I
            total = contagio + gamma * I
            t += e[j] / total
            if t >= SEMANAS:
                return x
            if v[j] * total < contagio:
                S -= 1
                I += 1
                x[int(t)] += 1
            else:
                I -= 1
                if I == 0:
                    return x
    return x


def simular(escenario, rng):
    _, esperados, k, re0, azar, _ = escenario
    gamma = 7 / DIAS
    x = contagios_semanales_rapido(re0 * gamma, gamma, I0, N, SEMANAS, PASOS_POR_SEMANA)
    rho = esperados / x.sum()
    apagados = 0
    if azar:
        x = brote_con_azar(re0, rng)
        while x.sum() < BROTE_MINIMO:
            apagados += 1
            x = brote_con_azar(re0, rng)
    mu = rho * x
    casos = rng.poisson(mu) if k == 0 else rng.negative_binomial(1 / k, 1 / (1 + k * mu))
    return casos, rho, apagados


def una_serie(tarea):
    e, s = tarea
    escenario = ESCENARIOS[e]
    grupo, esperados, k, re0, azar, analisis = escenario
    rng = np.random.default_rng([SEMILLA, e, s])
    casos, rho, apagados = simular(escenario, rng)
    arranques = rng.random((ARRANQUES, 5))
    filas = []
    for dias in analisis:
        fijo = {} if dias is None else {1: float(a_caja([1.0, dias, 0.01, 0.1, 10.0])[1])}
        res = [ajustar(u0, casos, N, "L-BFGS-B", fijo) for u0 in arranques]
        u, d, _, _ = min(res, key=lambda r: r[1])
        coinciden = sum(r[1] < d + 0.1 for r in res)
        verdad = a_caja([re0, DIAS, rho, k, I0])
        con_re = {**fijo, 0: float(verdad[0])}
        d_fijo = min(ajustar(a, casos, N, "L-BFGS-B", con_re)[1] for a in (u, verdad))
        p = de_caja(u)
        converge = coinciden >= 2 and d_fijo > d - 0.1
        filas.append({"escenario": e, "grupo": grupo, "casos_esperados": esperados, "k_verdadero": k, "Re_verdadero": re0,
                      "contagios_con_azar": azar, "gamma": "libre" if dias is None else f"fijo en {dias:g} días", "serie": s,
                      "casos": int(casos.sum()), "apagados_antes": apagados, **dict(zip(NOMBRES, p)), "D": d,
                      "D_con_Re_verdadero": d_fijo, "arranques_que_coinciden": coinciden, "converge": converge,
                      "error_relativo_Re": p[0] / re0 - 1, "contiene_verdad": bool(converge and d_fijo - d < UMBRAL),
                      "en_un_limite": ",".join(n for i, n in enumerate(NOMBRES) if i not in fijo and n != "k"
                                               and (u[i] < 1e-4 or u[i] > 1 - 1e-4))})
    return filas


def resumir(series):
    filas = []
    claves = ["escenario", "grupo", "casos_esperados", "k_verdadero", "Re_verdadero", "contagios_con_azar", "gamma"]
    for c, g in series.groupby(claves, sort=False):
        ok = g[g["converge"]]
        f = {**dict(zip(claves, c)), "series": len(g), "no_convergen": int((~g["converge"]).sum()),
             "converge_%": 100 * g["converge"].mean(), "Re_mediana": ok["Re0"].median(),
             "Re_p5": ok["Re0"].quantile(0.05), "Re_p95": ok["Re0"].quantile(0.95),
             "sesgo_mediana_%": 100 * ok["error_relativo_Re"].median(),
             "error_menor_20_%": 100 * (g["converge"] & (g["error_relativo_Re"].abs() < 0.20)).mean(),
             "intervalo_acierta_%": 100 * g["contiene_verdad"].mean(),
             "con_parametro_en_limite_%": 100 * (g["en_un_limite"] != "").mean(), "apagados": int(g["apagados_antes"].sum())}
        f["alcanza"] = all((abs(f[n]) <= v) if signo == "abs<=" else (f[n] >= v) for n, (v, signo) in CRITERIOS.items())
        filas.append(f)
    return pd.DataFrame(filas)


def figura(tabla, ruta, n):
    titulos = {"converge_%": "Series que convergen (%)", "sesgo_mediana_%": "Sesgo de la mediana de Re(0) (%)",
               "error_menor_20_%": "Series con error menor de 20 % (%)", "intervalo_acierta_%": "Intervalos que aciertan (%)"}
    fig, ejes = plt.subplots(2, 2, figsize=(10, 7), sharex=True)
    t = tabla[tabla["grupo"] == "tamaño"]
    for ax, (col, (limite, signo)) in zip(ejes.flat, CRITERIOS.items()):
        for gamma, color in (("fijo en 5 días", "#257de0"), ("libre", "#f47230")):
            for k, ls, marca in ((0.2, "-", "o"), (0.0, "--", "s")):
                g = t[(t["gamma"] == gamma) & (t["k_verdadero"] == k)].sort_values("casos_esperados")
                ax.plot(g["casos_esperados"], g[col], color=color, ls=ls, lw=2, marker=marca, ms=6, mec="white", mew=0.8,
                        label=f"γ {gamma}, k = {k:g}".replace(".", ","))
        for v in ((-limite, limite) if signo == "abs<=" else (limite,)):
            ax.axhline(v, color="#666666", lw=1, ls=":")
        ax.set_xscale("log")
        ax.set_xticks(sorted(TAMANOS), [str(c) for c in sorted(TAMANOS)])
        ax.minorticks_off()
        ax.set_title(titulos[col], loc="left", fontsize=10, color="#191919")
        ax.grid(True, color="#e6e6e6", lw=0.6)
        ax.tick_params(colors="#666666", length=0)
        for lado in ax.spines.values():
            lado.set_visible(False)
    for ax in ejes[1]:
        ax.set_xlabel("Casos esperados en el brote")
    manijas, nombres = ejes[0, 0].get_legend_handles_labels()
    fig.legend(manijas, nombres, loc="lower center", ncol=4, frameon=False, fontsize=9)
    fig.suptitle(f"¿Cuántos casos hacen falta? · simulado, {n} series por punto · línea de puntos: criterio del encargo",
                 x=0.01, ha="left", fontsize=11, color="#191919")
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    fig.savefig(ruta, dpi=160)
    plt.close(fig)


def main():
    piloto = "--piloto" in sys.argv
    n = 4 if piloto else 100
    prefijo = "05_piloto_" if piloto else "05_"
    SALIDA.mkdir(parents=True, exist_ok=True)
    tareas = [(e, s) for s in range(n) for e in range(len(ESCENARIOS))]
    inicio = time.perf_counter()
    filas = []
    with Pool(PROCESOS) as pool:
        for hechas, r in enumerate(pool.imap_unordered(una_serie, tareas, chunksize=1), 1):
            filas += r
            if hechas % 150 == 0:
                print(f"{hechas}/{len(tareas)} series, {(time.perf_counter() - inicio) / 60:.1f} min", flush=True)
    series = pd.DataFrame(filas).sort_values(["escenario", "gamma", "serie"]).reset_index(drop=True)
    tabla = resumir(series)
    series.to_csv(SALIDA / f"{prefijo}series.csv", index=False)
    tabla.to_csv(SALIDA / f"{prefijo}resumen.csv", index=False)
    meta = {"simulado": True, "semilla": SEMILLA, "series_por_combinacion": n, "arranques": ARRANQUES, "N": N,
            "dias_verdadero": DIAS, "I0": I0, "paso_semanas": 1 / PASOS_POR_SEMANA, "criterios": CRITERIOS,
            "ajustes_que_no_convergen": int((~series["converge"]).sum()), "ajustes": len(series)}
    (SALIDA / f"{prefijo}resumen.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    figura(tabla, SALIDA / f"{prefijo}tamano_brote.png", n)
    pd.set_option("display.width", 250, "display.max_columns", 30)
    print(tabla.drop(columns=["escenario", "grupo", "series"]).round(2).to_string(index=False))
    print(f"Total: {(time.perf_counter() - inicio) / 60:.1f} min")


if __name__ == "__main__":
    main()
