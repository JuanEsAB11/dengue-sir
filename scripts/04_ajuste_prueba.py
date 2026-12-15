"""Ajuste de un brote simulado de 1000 casos esperados: dos optimizadores y perfiles.

Encargo 03, paso 3. Todo es simulado.
Uso: python scripts/04_ajuste_prueba.py     Salida: resultados/simulado/04_*
"""
import json
import time
from multiprocessing import Pool
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from ajuste import (LIMITES, NOMBRES, PASOS_POR_SEMANA, UMBRAL, a_caja, ajustar, de_caja, desviacion, intervalo, perfil)
from sir import contagios_semanales, contagios_semanales_rapido, integrar

SALIDA = Path(__file__).resolve().parents[1] / "resultados" / "simulado"
SEMILLA, N, SEMANAS, ARRANQUES = 2026, 100_000, 52, 50
RE0, DIAS, K, I0, CASOS_ESPERADOS = 1.5, 5.0, 0.2, 10.0, 1000
METODOS = ["L-BFGS-B", "Nelder-Mead"]
ETIQUETAS = {"Re0": "Re(0)", "dias": "Periodo infeccioso (días)", "rho": "Fracción efectiva ρ",
             "k": "Dispersión k", "I0": "I(0)"}
AZUL, NARANJA, TINTA, GRIS = "#257de0", "#f47230", "#191919", "#666666"


def simular():
    gamma = 7 / DIAS
    x = contagios_semanales_rapido(RE0 * gamma, gamma, I0, N, SEMANAS, PASOS_POR_SEMANA)
    rho = CASOS_ESPERADOS / x.sum()
    rng = np.random.default_rng(SEMILLA)
    casos = rng.negative_binomial(1 / K, 1 / (1 + K * rho * x))
    return casos, np.array([RE0, DIAS, rho, K, I0]), rng.random((ARRANQUES, 5))


def comprobar_version_rapida():
    peor = 0.0
    for re0 in (1.2, 2.0, 10.0):
        for dias in (2.0, 5.0, 21.0):
            g = 7 / dias
            a = contagios_semanales_rapido(re0 * g, g, I0, N, SEMANAS, PASOS_POR_SEMANA)
            b = contagios_semanales(integrar(re0 * g, g, I0, N, SEMANAS, PASOS_POR_SEMANA))
            peor = max(peor, float(np.abs(a - b).max()))
    return peor


def _ajustar(t):
    metodo, numero, u0, casos, fijos = t
    inicio = time.perf_counter()
    u, d, n, ok = ajustar(u0, casos, N, metodo, fijos)
    return metodo, numero, u, d, n, ok, time.perf_counter() - inicio


def _perfil(t):
    i, u, d, casos, fijos = t
    return perfil(i, u, d, casos, N, fijos)


def estilo(ax):
    ax.grid(True, color="#e6e6e6", lw=0.6)
    ax.tick_params(colors=GRIS, length=0)
    for lado in ax.spines.values():
        lado.set_visible(False)


def figura_ajuste(casos, mejor, verdad, tabla):
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.4))
    semanas = np.arange(1, SEMANAS + 1)
    a.plot(semanas, casos, "o", color=GRIS, ms=5, label="casos simulados")
    for p, color, ls, texto in ((verdad, NARANJA, "--", "curva verdadera"), (mejor, AZUL, "-", "curva ajustada")):
        g = 7 / p[1]
        a.plot(semanas, p[2] * contagios_semanales_rapido(p[0] * g, g, p[4], N, SEMANAS, PASOS_POR_SEMANA),
               color=color, lw=2, ls=ls, label=texto)
    a.set_xlim(0, 30)
    a.set(xlabel="Semana", ylabel="Casos por semana")
    a.set_title("Brote simulado y ajuste", loc="left", color=TINTA)
    a.legend(frameon=False)
    minimo = tabla["D"].min()
    for m, color, marca in zip(METODOS, (AZUL, NARANJA), "os"):
        d = np.sort(tabla.loc[tabla["metodo"] == m, "D"].to_numpy()) - minimo
        b.semilogy(np.arange(1, len(d) + 1), np.maximum(d, 1e-8), color=color, lw=1.5, marker=marca, ms=5, mec="white",
                   mew=0.6, label=m)
    b.axhline(0.1, color=GRIS, lw=1, ls="--")
    b.annotate("límite para «llegó al mejor valor»", (1, 0.1), xytext=(0, 4), textcoords="offset points", color=GRIS, fontsize=9)
    b.set(xlabel="Arranques, del mejor al peor", ylabel="−2·log L por encima del mejor")
    b.set_title("¿Llegan todos al mismo sitio?", loc="left", color=TINTA)
    b.legend(frameon=False, loc="center left")
    for ax in (a, b):
        estilo(ax)
    fig.tight_layout()
    fig.savefig(SALIDA / "04_ajuste.png", dpi=160)
    plt.close(fig)


def figura_perfiles(perfiles, d_mejor, verdad, fijo):
    fig, ejes = plt.subplots(2, 3, figsize=(11, 6.6), sharey=True)
    paneles = [(ETIQUETAS[n], NOMBRES.index(n), perfiles[n], d_mejor) for n in NOMBRES]
    paneles.append(("Re(0), con γ fijo en el valor verdadero", 0, fijo[0], fijo[1]))
    for ax, (titulo, i, puntos, d0) in zip(ejes.flat, paneles):
        x = [de_caja(p[2])[i] for p in puntos]
        ax.plot(x, [p[1] - d0 for p in puntos], color=AZUL, lw=2)
        ax.axhline(UMBRAL, color=GRIS, lw=1, ls="--")
        ax.axvline(verdad[i], color=NARANJA, lw=1.5)
        if NOMBRES[i] in ("rho", "I0"):
            ax.set_xscale("log")
            marcas = [0.01, 0.02, 0.04] if NOMBRES[i] == "rho" else [2, 5, 10, 20, 50]
            ax.set_xticks(marcas, [str(m).replace(".", ",") for m in marcas])
            ax.minorticks_off()
        ax.set_ylim(0, 8)
        ax.set_title(titulo, loc="left", color=TINTA, fontsize=10)
        estilo(ax)
    for ax in ejes[:, 0]:
        ax.set_ylabel("Aumento de −2·log L")
    fig.suptitle("Perfiles de verosimilitud · simulado · línea naranja: valor verdadero · discontinua: umbral del 95 % (3,84)",
                 x=0.01, ha="left", fontsize=10, color=TINTA)
    fig.tight_layout()
    fig.savefig(SALIDA / "04_perfiles.png", dpi=160)
    plt.close(fig)


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    casos, verdad, u0 = simular()
    fijo_dias = {1: float(a_caja(verdad)[1])}
    with Pool(4) as pool:
        res = pool.map(_ajustar, [(m, j, u0[j], casos, None) for m in METODOS for j in range(ARRANQUES)], chunksize=1)
        tabla = pd.DataFrame([{"metodo": m, "arranque": j, **dict(zip(NOMBRES, de_caja(u))), "D": d, "evaluaciones": n,
                               "converge": ok} for m, j, u, d, n, ok, _ in res])
        tiempos = pd.DataFrame([(r[0], r[6]) for r in res], columns=["metodo", "s"])
        _, _, u, d, *_ = min(res, key=lambda r: r[3])
        mejor = de_caja(u)
        # gamma fijo en el valor verdadero: mismos arranques, solo L-BFGS-B
        res_f = pool.map(_ajustar, [("L-BFGS-B", j, u0[j], casos, fijo_dias) for j in range(ARRANQUES)], chunksize=1)
        _, _, uf, df, *_ = min(res_f, key=lambda r: r[3])
        t0 = time.perf_counter()
        tareas = [(i, u, d, casos, None) for i in range(5)] + [(0, uf, df, casos, fijo_dias)]
        salidas = pool.map(_perfil, tareas, chunksize=1)
        t_perfiles = time.perf_counter() - t0
    perfiles = dict(zip(NOMBRES, salidas[:5]))
    d_min_perfiles = min(p[1] for s in salidas[:5] for p in s)

    resumen = {
        "simulado": True, "semilla": SEMILLA, "casos_totales": int(casos.sum()), "casos_esperados": CASOS_ESPERADOS,
        "diferencia_maxima_version_rapida": comprobar_version_rapida(),
        "verdad": dict(zip(NOMBRES, map(float, verdad))), "D_en_la_verdad": desviacion(verdad, casos, N),
        "mejor": dict(zip(NOMBRES, map(float, mejor))), "D_mejor": d,
        "D_mejor_con_paso_1/64": desviacion(mejor, casos, N, 64),
        "perfil_encuentra_algo_mejor_por": max(0.0, d - d_min_perfiles),
        "metodos": {}, "intervalos_95": {}, "umbral": UMBRAL,
    }
    for m, g in tabla.groupby("metodo"):
        resumen["metodos"][m] = {"llegan_al_mejor": int((g["D"] < d + 0.1).sum()), "arranques": len(g),
                                 "declaran_convergencia": int(g["converge"].sum()),
                                 "declaran_convergencia_sin_llegar": int((g["converge"] & (g["D"] >= d + 0.1)).sum()),
                                 "mediana_evaluaciones": float(g["evaluaciones"].median())}
    for i, n in enumerate(NOMBRES):
        resumen["intervalos_95"][n] = {"intervalo": intervalo(i, perfiles[n], d), "limites_busqueda": LIMITES[n]}
    resumen["gamma_fijo"] = {"mejor": dict(zip(NOMBRES, map(float, de_caja(uf)))), "D_mejor": df,
                             "llegan_al_mejor": int(sum(r[3] < df + 0.1 for r in res_f)),
                             "intervalo_95_Re0": intervalo(0, salidas[5], df)}
    pd.DataFrame({"semana": np.arange(1, SEMANAS + 1), "casos": casos}).to_csv(SALIDA / "04_casos.csv", index=False)
    tabla.to_csv(SALIDA / "04_arranques.csv", index=False)
    pd.DataFrame([{"perfil": n, "aumento_D": p[1] - d0, **dict(zip(NOMBRES, de_caja(p[2])))}
                  for n, s, d0 in [*((n, perfiles[n], d) for n in NOMBRES), ("Re0 con gamma fijo", salidas[5], df)]
                  for p in s]).to_csv(SALIDA / "04_perfiles.csv", index=False)
    (SALIDA / "04_resumen.json").write_text(json.dumps(resumen, indent=2, ensure_ascii=False), encoding="utf-8")
    t = {"segundos_por_ajuste_mediana": tiempos.groupby("metodo")["s"].median().round(3).to_dict(),
         "segundos_por_ajuste_maximo": tiempos.groupby("metodo")["s"].max().round(3).to_dict(),
         "segundos_seis_perfiles": round(t_perfiles, 1), "procesos": 4, "nota": "cambia en cada corrida"}
    (SALIDA / "04_tiempos.json").write_text(json.dumps(t, indent=2, ensure_ascii=False), encoding="utf-8")
    figura_ajuste(casos, mejor, verdad, tabla)
    figura_perfiles(perfiles, d, verdad, (salidas[5], df))
    print(json.dumps(resumen, indent=1, ensure_ascii=False))
    print(json.dumps(t, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
