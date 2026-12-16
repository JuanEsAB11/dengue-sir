"""¿Son confiables los intervalos de la velocidad de crecimiento, r = gamma (Re(0) - 1)? docs/MODELO.md, ecuación 9.

Todo es simulado, con las mismas series y el mismo ajuste de scripts/07_gamma_por_zona.py. Uso:
    python scripts/08_crecimiento.py             100 pares por caso
    python scripts/08_crecimiento.py --piloto    4 pares, en 08_piloto_*
Salida: resultados/simulado/08_*

Criterios, escritos antes de ver los resultados (los mismos del encargo 04, parte C):
- el intervalo del 95 % de r contiene el valor verdadero en al menos 90 % de los pares;
- si r es igual en las dos zonas, se declara diferencia como máximo en 10 %;
- si r es distinta, se declara una diferencia al revés como máximo en 5 %.
Lo que no converge cuenta como fallo en los tres. La diferencia se declara si obligar a una sola r sube la suma de Q en más
de 3,84. r va por semana.
"""
import importlib
import json
import sys
import time
from multiprocessing import Pool

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from ajuste import UMBRAL, a_caja, de_caja

z07 = importlib.import_module("07_gamma_por_zona")
SALIDA, SEMILLA, ARRANQUES, ESCENARIOS, DIAS_B, CAJA = z07.SALIDA, z07.SEMILLA, z07.ARRANQUES, z07.ESCENARIOS, z07.DIAS_B, z07.CAJA
PROCESOS = 8
COBERTURA_MINIMA, FALSAS_MAXIMO, REVES_MAXIMO = 90, 10, 5
R_CAJA = (-0.3, 3.0)


def dias_de(u_t):
    return float(de_caja([0.5, u_t, 0.5, 0.5, 0.5])[1])


def velocidad(u):
    p = de_caja(u)
    return float(7 / p[1] * (p[0] - 1))


def completo(r, resto):
    """Vector de la caja con el Re(0) que corresponde a r y al T de `resto`."""
    re0 = min(max(1 + r * dias_de(resto[0]) / 7, 0.5), 10.0)
    return [float(a_caja([re0, 17.0, 0.01, 0.1, 10.0])[0]), *resto]


def ajuste_r_fija(r, resto, casos, zona):
    def f(v):
        return z07.objetivo(completo(r, v), casos, zona)
    return z07.minimizar(f, np.array(resto), CAJA[1:], [f] * 4)


def ajuste_r_comun(ua, ub, casos_a, casos_b):
    def fa(v):
        return z07.objetivo(completo(v[0], v[1:5]), casos_a, "A")

    def fb(v):
        return z07.objetivo(completo(v[0], v[5:9]), casos_b, "B")

    def f(v):
        return fa(v) + fb(v)
    inicio = np.concatenate([[(velocidad(ua) + velocidad(ub)) / 2], ua[1:], ub[1:]])
    return z07.minimizar(f, inicio, [R_CAJA] + CAJA[1:] * 2, [f] + [fa] * 4 + [fb] * 4)[1]


def extremo(u, d, casos, zona, sentido):
    """Extremo del intervalo de r. None si llega al borde."""
    dentro, resto, paso = velocidad(u), u[1:], 0.02
    sube_dentro, menor = 0.0, d
    while True:
        fuera = min(max(dentro + sentido * paso, R_CAJA[0]), R_CAJA[1])
        r, v = ajuste_r_fija(fuera, resto, casos, zona)
        menor = min(menor, v)
        if v - d > UMBRAL:
            break
        if fuera in R_CAJA:
            return None, menor
        dentro, resto, sube_dentro, paso = fuera, r, v - d, paso * 1.5
    sube_fuera = v - d
    for _ in range(12):
        if abs(fuera - dentro) < 1e-4:
            break
        a, b = np.sqrt(max(sube_dentro, 0)), np.sqrt(sube_fuera)
        medio = dentro + np.clip((np.sqrt(UMBRAL) - a) / (b - a), 0.1, 0.9) * (fuera - dentro)
        r, v = ajuste_r_fija(medio, resto, casos, zona)
        menor = min(menor, v)
        if v - d > UMBRAL:
            fuera, sube_fuera = medio, v - d
        else:
            dentro, resto, sube_dentro = medio, r, v - d
        if abs(v - d - UMBRAL) < 0.01:
            dentro = medio
            break
    return float(dentro), menor


def un_par(tarea):
    e, s = tarea
    dias_a, re_a, re_b, esperados = ESCENARIOS[e]
    rng = np.random.default_rng([SEMILLA, 6, e, s])
    datos = {"A": z07.simular(re_a, dias_a, esperados, rng), "B": z07.simular(re_b, DIAS_B, esperados, rng)}
    rng = np.random.default_rng([SEMILLA, 7, e, s])           # los mismos arranques de la parte C
    verdad = {"A": 7 / dias_a * (re_a - 1), "B": 7 / DIAS_B * (re_b - 1)}
    fila = {"escenario": e, "dias_A": dias_a, "dias_B": DIAS_B, "Re_A": re_a, "Re_B": re_b, "casos_esperados": esperados, "par": s,
            "r_A": verdad["A"], "r_B": verdad["B"]}
    ajustes, converge = {}, True
    for z in "AB":
        u0s = rng.random((ARRANQUES, 5))
        u0s[:, 1] = CAJA[1][0] + (CAJA[1][1] - CAJA[1][0]) * u0s[:, 1]
        res = [z07.ajuste_libre(u0, datos[z], z) for u0 in u0s]
        u, d = min(res, key=lambda r: r[1])
        ajustes[z] = u, d
        bajo, m1 = extremo(u, d, datos[z], z, -1)
        alto, m2 = extremo(u, d, datos[z], z, 1)
        d_verdad = ajuste_r_fija(verdad[z], u[1:], datos[z], z)[1]
        converge &= sum(r[1] < d + 0.1 for r in res) >= 2 and min(m1, m2, d_verdad) > d - 0.1
        fila |= {f"Re_{z}_estimado": de_caja(u)[0], f"r_{z}_estimada": velocidad(u), f"r_{z}_bajo": bajo, f"r_{z}_alto": alto,
                 f"r_{z}_dentro": bool(d_verdad - d <= UMBRAL)}
    aumento = ajuste_r_comun(ajustes["A"][0], ajustes["B"][0], datos["A"], datos["B"]) - ajustes["A"][1] - ajustes["B"][1]
    return fila | {"aumento": aumento, "converge": bool(converge and aumento > -0.1), "hay_diferencia": bool(aumento > UMBRAL),
                   "A_mayor_estimada": bool(fila["r_A_estimada"] > fila["r_B_estimada"])}


def resumir(pares):
    claves = ["escenario", "dias_A", "dias_B", "Re_A", "Re_B", "casos_esperados", "r_A", "r_B"]
    filas = []
    for c, g in pares.groupby(claves, sort=False):
        f, ok = dict(zip(claves, c)), g["converge"]
        f |= {"pares": len(g), "no_convergen": int((~ok).sum())}
        for z in "AB":
            f |= {f"r_{z}_mediana": g.loc[ok, f"r_{z}_estimada"].median(), f"r_{z}_bajo_mediana": g.loc[ok, f"r_{z}_bajo"].median(),
                  f"r_{z}_alto_mediana": g.loc[ok, f"r_{z}_alto"].median(), f"cobertura_{z}_%": 100 * (g[f"r_{z}_dentro"] & ok).mean()}
        f["cumple"] = min(f["cobertura_A_%"], f["cobertura_B_%"]) >= COBERTURA_MINIMA
        if abs(f["r_A"] - f["r_B"]) < 1e-12:
            f["diferencia_falsa_%"] = 100 * (g["hay_diferencia"] | ~ok).mean()
            f["cumple"] &= f["diferencia_falsa_%"] <= FALSAS_MAXIMO
        else:
            bien = g["A_mayor_estimada"] == (f["r_A"] > f["r_B"])
            f["detecta_%"] = 100 * (g["hay_diferencia"] & ok & bien).mean()
            f["al_reves_%"] = 100 * ((g["hay_diferencia"] & ~bien) | ~ok).mean()
            f["cumple"] &= f["al_reves_%"] <= REVES_MAXIMO
        filas.append(f)
    return pd.DataFrame(filas)


def figura(tabla, ruta, n):
    fig, ejes = plt.subplots(1, 2, figsize=(11, 5.6), sharey=True, sharex=True)
    for ax, casos in zip(ejes, (100, 500)):
        t = tabla[tabla["casos_esperados"] == casos].reset_index(drop=True)
        for y, f in t.iterrows():
            for z, dy, color, marca in (("A", -0.16, "#257de0", "o"), ("B", 0.16, "#f47230", "s")):
                ax.plot([f[f"r_{z}_bajo_mediana"], f[f"r_{z}_alto_mediana"]], [y + dy] * 2, color=color, lw=2)
                ax.plot(f[f"r_{z}_mediana"], y + dy, marca, color=color, ms=7, mec="white", mew=0.8,
                        label=f"zona {z} ({'fresca' if z == 'A' else 'cálida'}), intervalo mediano" if y == 0 else None)
                ax.plot(f[f"r_{z}"], y + dy, "|", color="#191919", ms=11, mew=2, label="valor verdadero" if y == 0 and z == "B" else None)
        ax.set_yticks(range(len(t)), [f"A {f['dias_A']:g} d · {f['Re_A']:g} y {f['Re_B']:g}".replace(".", ",") for _, f in t.iterrows()])
        ax.set_title(f"{casos} casos por zona", loc="left", fontsize=10, color="#191919")
        ax.set_xlabel("velocidad de crecimiento, por semana")
        ax.grid(True, axis="x", color="#e6e6e6", lw=0.6)
        ax.tick_params(colors="#666666", length=0)
        for lado in ax.spines.values():
            lado.set_visible(False)
    ejes[0].invert_yaxis()
    fig.legend(*ejes[0].get_legend_handles_labels(), loc="lower center", ncol=3, frameon=False, fontsize=9)
    fig.suptitle(f"Velocidad de crecimiento inicial · {n} pares simulados por caso", x=0.01, ha="left", fontsize=10, color="#191919")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(ruta, dpi=160)
    plt.close(fig)


def main():
    piloto = "--piloto" in sys.argv
    n, prefijo = (4, "08_piloto_") if piloto else (100, "08_")
    tareas = [(e, s) for s in range(n) for e in range(len(ESCENARIOS))]
    inicio, filas = time.perf_counter(), []
    with Pool(PROCESOS) as pool:
        for hechas, r in enumerate(pool.imap_unordered(un_par, tareas, chunksize=1), 1):
            filas.append(r)
            if hechas % 260 == 0:
                print(f"{hechas}/{len(tareas)} pares, {(time.perf_counter() - inicio) / 60:.1f} min", flush=True)
    pares = pd.DataFrame(filas).sort_values(["escenario", "par"]).reset_index(drop=True)
    tabla = resumir(pares)
    pares.to_csv(SALIDA / f"{prefijo}pares.csv", index=False)
    tabla.to_csv(SALIDA / f"{prefijo}resumen.csv", index=False)
    # La misma r con un gamma fijo y equivocado: sale de la parte B.
    b = pd.read_csv(SALIDA / "06_pares.csv")
    b = b[b["converge"]]
    b["r"] = 7 / b["dias_fijado"] * (b["Re_B_estimado"] - 1)
    b["relativa"] = b["r"] / (7 / DIAS_B * (b["Re_B"] - 1))
    meta = {"simulado": True, "semilla": SEMILLA, "pares_por_caso": n,
            "criterios": {"cobertura_% >=": COBERTURA_MINIMA, "diferencia_falsa_% <=": FALSAS_MAXIMO, "al_reves_% <=": REVES_MAXIMO},
            "casos_que_cumplen": int(tabla["cumple"].sum()), "casos": len(tabla), "no_convergen": int((~pares["converge"]).sum()),
            "intervalos_que_llegan_al_borde": int(pares[["r_A_bajo", "r_A_alto", "r_B_bajo", "r_B_alto"]].isna().sum().sum()),
            "r_estimada_sobre_verdadera_zona_B_mediana_segun_dias_fijados": {str(d): float(v) for d, v in b.groupby("dias_fijado")["relativa"].median().items()}}
    (SALIDA / f"{prefijo}resumen.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    figura(tabla, SALIDA / f"{prefijo}crecimiento.png", n)
    pd.set_option("display.width", 260, "display.max_columns", 40)
    print(tabla.drop(columns=["escenario", "dias_B", "pares"]).round(3).to_string(index=False))
    print(json.dumps(meta, ensure_ascii=False))
    print(f"Total: {(time.perf_counter() - inicio) / 60:.1f} min")


if __name__ == "__main__":
    main()
