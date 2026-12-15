"""¿Se arregla la comparación entre zonas al estimar un gamma por zona, con información previa? Encargo 04, parte C.

Todo es simulado, con las mismas series de scripts/06_orden_zonas.py. Uso:
    python scripts/07_gamma_por_zona.py             100 pares por caso
    python scripts/07_gamma_por_zona.py --piloto    4 pares, en 07_piloto_*
Salida: resultados/simulado/07_*

Se minimiza D + ((ln T - m) / s)^2 en cada zona, con T = 1/gamma en días. Es la información previa: T lognormal, con m y s
puestos para que el 95 % quede en el rango aprobado. El resto de parámetros no lleva información previa.
Definiciones, escritas antes de ver los resultados:
- Intervalo del 95 % de Re(0): valores cuyo mínimo, ajustando lo demás, sube 3,84 o menos.
- Hay diferencia si obligar a un solo Re(0), con un T por zona, sube la suma más de 3,84.
- Converge: en cada zona al menos 2 de 5 arranques quedan a menos de 0,1 del mejor, y ningún ajuste restringido da un
  valor menor que el libre. Lo que no converge cuenta como fallo en los tres criterios.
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
from scipy.optimize import minimize

from ajuste import UMBRAL, a_caja, de_caja, desviacion

zonas06 = importlib.import_module("06_orden_zonas")
SALIDA, SEMILLA, N, ARRANQUES = zonas06.SALIDA, zonas06.SEMILLA, zonas06.N, zonas06.ARRANQUES
ESCENARIOS, DIAS_B, simular = zonas06.ESCENARIOS, zonas06.DIAS_B, zonas06.simular
PROCESOS = 8

RANGOS = {"A": (15.0, 35.0), "B": (13.0, 23.0)}      # 95 % de la información previa, en días
PREVIA = {z: (np.log(a * b) / 2, np.log(b / a) / (2 * 1.959964)) for z, (a, b) in RANGOS.items()}
COBERTURA_MINIMA, FALSAS_MAXIMO, REVES_MAXIMO = 90, 10, 5


def u_dias(dias):
    """Posición de T en la escala de ajuste.py, que se prolonga más allá de sus 21 días."""
    base = a_caja([1.0, 2.0, 0.01, 0.1, 10.0])[1], a_caja([1.0, 21.0, 0.01, 0.1, 10.0])[1]
    return float(base[0] + (base[1] - base[0]) * np.log(dias / 2.0) / np.log(21.0 / 2.0))


CAJA = [(0.0, 1.0), (u_dias(5.0), u_dias(80.0)), (0.0, 1.0), (0.0, 1.0), (0.0, 1.0)]


def objetivo(u, casos, zona):
    p = de_caja(u)
    m, s = PREVIA[zona]
    return desviacion(p, casos, N) + ((np.log(p[1]) - m) / s) ** 2


def minimizar(f, u, caja, partes):
    """L-BFGS-B con diferencias centradas. `partes[i]`: función que solo contiene los términos que dependen de u[i]."""
    def gradiente(v, h=1e-5):
        g = np.empty(len(v))
        for i in range(len(v)):
            a, b = v.copy(), v.copy()
            a[i], b[i] = max(v[i] - h, caja[i][0]), min(v[i] + h, caja[i][1])
            g[i] = (partes[i](b) - partes[i](a)) / (b[i] - a[i])
        return g
    r = minimize(f, u, jac=gradiente, method="L-BFGS-B", bounds=caja, options={"maxiter": 500, "ftol": 1e-11, "gtol": 1e-4})
    return r.x, float(r.fun)


def ajuste_libre(u0, casos, zona):
    def f(v):
        return objetivo(v, casos, zona)
    return minimizar(f, np.array(u0), CAJA, [f] * 5)


def ajuste_re_fijo(u_re, resto, casos, zona):
    def f(v):
        return objetivo([u_re, *v], casos, zona)
    return minimizar(f, np.array(resto), CAJA[1:], [f] * 4)


def ajuste_comun(ua, ub, casos_a, casos_b):
    def fa(v):
        return objetivo([v[0], *v[1:5]], casos_a, "A")

    def fb(v):
        return objetivo([v[0], *v[5:9]], casos_b, "B")

    def f(v):
        return fa(v) + fb(v)
    inicio = np.concatenate([[(ua[0] + ub[0]) / 2], ua[1:], ub[1:]])
    return minimizar(f, inicio, CAJA[:1] + CAJA[1:] * 2, [f] + [fa] * 4 + [fb] * 4)[1]


def extremo(u, d, casos, zona, sentido):
    """Extremo del intervalo: donde el mínimo con Re(0) fijo sube UMBRAL. None si llega al borde de la caja."""
    dentro, resto, paso = u[0], u[1:], 0.03
    sube_dentro, menor = 0.0, d
    while True:
        fuera = min(max(dentro + sentido * paso, 0.0), 1.0)
        r, v = ajuste_re_fijo(fuera, resto, casos, zona)
        menor = min(menor, v)
        if v - d > UMBRAL:
            break
        if fuera in (0.0, 1.0):
            return None, menor
        dentro, resto, sube_dentro, paso = fuera, r, v - d, paso * 1.5
    sube_fuera = v - d
    for _ in range(12):
        if abs(fuera - dentro) < 5e-4:
            break
        # interpola en raíz cuadrada (la subida es casi cuadrática) sin acercarse demasiado a los extremos
        a, b = np.sqrt(max(sube_dentro, 0)), np.sqrt(sube_fuera)
        t = np.clip((np.sqrt(UMBRAL) - a) / (b - a), 0.1, 0.9)
        medio = dentro + t * (fuera - dentro)
        r, v = ajuste_re_fijo(medio, resto, casos, zona)
        menor = min(menor, v)
        if v - d > UMBRAL:
            fuera, sube_fuera = medio, v - d
        else:
            dentro, resto, sube_dentro = medio, r, v - d
        if abs(v - d - UMBRAL) < 0.01:
            dentro = medio
            break
    return float(de_caja([dentro, *resto])[0]), menor


def un_par(tarea):
    e, s = tarea
    dias_a, re_a, re_b, esperados = ESCENARIOS[e]
    rng = np.random.default_rng([SEMILLA, 6, e, s])          # las mismas series de la parte B
    datos = {"A": simular(re_a, dias_a, esperados, rng), "B": simular(re_b, DIAS_B, esperados, rng)}
    rng = np.random.default_rng([SEMILLA, 7, e, s])
    fila = {"escenario": e, "dias_A": dias_a, "dias_B": DIAS_B, "Re_A": re_a, "Re_B": re_b, "casos_esperados": esperados, "par": s,
            "casos_A": int(datos["A"].sum()), "casos_B": int(datos["B"].sum())}
    ajustes, converge = {}, True
    for z, verdad in (("A", re_a), ("B", re_b)):
        u0s = rng.random((ARRANQUES, 5))
        u0s[:, 1] = CAJA[1][0] + (CAJA[1][1] - CAJA[1][0]) * u0s[:, 1]
        res = [ajuste_libre(u0, datos[z], z) for u0 in u0s]
        u, d = min(res, key=lambda r: r[1])
        ajustes[z] = u, d
        bajo, m1 = extremo(u, d, datos[z], z, -1)
        alto, m2 = extremo(u, d, datos[z], z, 1)
        u_verdad = float(a_caja([verdad, 17.0, 0.01, 0.1, 10.0])[0])
        d_verdad = ajuste_re_fijo(u_verdad, u[1:], datos[z], z)[1]
        converge &= sum(r[1] < d + 0.1 for r in res) >= 2 and min(m1, m2, d_verdad) > d - 0.1
        p = de_caja(u)
        fila |= {f"Re_{z}_estimado": p[0], f"dias_{z}_estimado": p[1], f"Re_{z}_bajo": bajo, f"Re_{z}_alto": alto,
                 f"Re_{z}_dentro": bool(d_verdad - d <= UMBRAL)}
    aumento = ajuste_comun(ajustes["A"][0], ajustes["B"][0], datos["A"], datos["B"]) - ajustes["A"][1] - ajustes["B"][1]
    converge = bool(converge and aumento > -0.1)
    return fila | {"aumento": aumento, "converge": converge, "hay_diferencia": bool(aumento > UMBRAL),
                   "A_mayor_estimado": bool(fila["Re_A_estimado"] > fila["Re_B_estimado"])}


def resumir(pares):
    claves = ["escenario", "dias_A", "dias_B", "Re_A", "Re_B", "casos_esperados"]
    filas = []
    for c, g in pares.groupby(claves, sort=False):
        f, ok = dict(zip(claves, c)), g["converge"]
        f |= {"pares": len(g), "no_convergen": int((~ok).sum())}
        for z in "AB":
            f |= {f"Re_{z}_mediana": g.loc[ok, f"Re_{z}_estimado"].median(), f"Re_{z}_bajo_mediana": g.loc[ok, f"Re_{z}_bajo"].median(),
                  f"Re_{z}_alto_mediana": g.loc[ok, f"Re_{z}_alto"].median(), f"cobertura_{z}_%": 100 * (g[f"Re_{z}_dentro"] & ok).mean()}
        f["cumple"] = min(f["cobertura_A_%"], f["cobertura_B_%"]) >= COBERTURA_MINIMA
        if f["Re_A"] == f["Re_B"]:
            f["diferencia_falsa_%"] = 100 * (g["hay_diferencia"] | ~ok).mean()
            f["cumple"] &= f["diferencia_falsa_%"] <= FALSAS_MAXIMO
        else:
            bien = g["A_mayor_estimado"] == (f["Re_A"] > f["Re_B"])
            f["detecta_%"] = 100 * (g["hay_diferencia"] & ok & bien).mean()
            f["al_reves_%"] = 100 * ((g["hay_diferencia"] & ~bien) | ~ok).mean()
            f["orden_bien_%"] = 100 * (bien & ok).mean()
            f["cumple"] &= f["al_reves_%"] <= REVES_MAXIMO
        filas.append(f)
    return pd.DataFrame(filas)


def figura(tabla, ruta, n):
    fig, ejes = plt.subplots(1, 2, figsize=(11, 5.6), sharey=True, sharex=True)
    for ax, casos in zip(ejes, (100, 500)):
        t = tabla[tabla["casos_esperados"] == casos].reset_index(drop=True)
        for y, f in t.iterrows():
            for z, dy, color, marca in (("A", -0.16, "#257de0", "o"), ("B", 0.16, "#f47230", "s")):
                uno = y == 0
                ax.plot([f[f"Re_{z}_bajo_mediana"], f[f"Re_{z}_alto_mediana"]], [y + dy] * 2, color=color, lw=2)
                ax.plot(f[f"Re_{z}_mediana"], y + dy, marca, color=color, ms=7, mec="white", mew=0.8,
                        label=f"zona {z} ({'fresca' if z == 'A' else 'cálida'}), intervalo mediano" if uno else None)
                ax.plot(f[f"Re_{z}"], y + dy, "|", color="#191919", ms=11, mew=2, label="valor verdadero" if uno and z == "B" else None)
        ax.set_yticks(range(len(t)), [f"A {f['dias_A']:g} d · {f['Re_A']:g} y {f['Re_B']:g}".replace(".", ",") for _, f in t.iterrows()])
        ax.set_title(f"{casos} casos por zona", loc="left", fontsize=10, color="#191919")
        ax.set_xlabel("Re(0)")
        ax.grid(True, axis="x", color="#e6e6e6", lw=0.6)
        ax.tick_params(colors="#666666", length=0)
        for lado in ax.spines.values():
            lado.set_visible(False)
    ejes[0].invert_yaxis()
    fig.legend(*ejes[0].get_legend_handles_labels(), loc="lower center", ncol=3, frameon=False, fontsize=9)
    fig.suptitle(f"Re(0) con un γ por zona e información previa · {n} pares simulados por caso", x=0.01, ha="left", fontsize=10, color="#191919")
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(ruta, dpi=160)
    plt.close(fig)


def main():
    piloto = "--piloto" in sys.argv
    n, prefijo = (4, "07_piloto_") if piloto else (100, "07_")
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
    meta = {"simulado": True, "semilla": SEMILLA, "pares_por_caso": n, "informacion_previa_dias_95%": RANGOS,
            "mediana_previa_dias": {z: float(np.exp(m)) for z, (m, _) in PREVIA.items()},
            "criterios": {"cobertura_% >=": COBERTURA_MINIMA, "diferencia_falsa_% <=": FALSAS_MAXIMO, "al_reves_% <=": REVES_MAXIMO},
            "casos_que_cumplen": int(tabla["cumple"].sum()), "casos": len(tabla), "no_convergen": int((~pares["converge"]).sum()),
            "intervalos_que_llegan_al_borde": int(pares[["Re_A_bajo", "Re_A_alto", "Re_B_bajo", "Re_B_alto"]].isna().sum().sum())}
    (SALIDA / f"{prefijo}resumen.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    figura(tabla, SALIDA / f"{prefijo}gamma_por_zona.png", n)
    pd.set_option("display.width", 260, "display.max_columns", 40)
    print(tabla.drop(columns=["escenario", "dias_B", "pares"]).round(2).to_string(index=False))
    print(json.dumps(meta, ensure_ascii=False))
    print(f"Total: {(time.perf_counter() - inicio) / 60:.1f} min")


if __name__ == "__main__":
    main()
