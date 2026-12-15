"""¿Se sabe qué zona transmite más si gamma está mal fijado? Encargo 04, parte B.

Todo es simulado. Uso:
    python scripts/06_orden_zonas.py             100 pares por combinación
    python scripts/06_orden_zonas.py --piloto    4 pares, en 06_piloto_*
Salida: resultados/simulado/06_*

Zona A: fresca. Zona B: cálida. Cada par se ajusta con el mismo gamma fijo en las dos zonas.
Definiciones, escritas antes de ver los resultados:
- Converge: en cada zona, al menos 2 de 5 arranques quedan a menos de 0,1 (en -2 log L) del mejor, y el ajuste
  con un solo Re(0) para las dos zonas no es mejor que los dos ajustes por separado.
- Hay diferencia si obligar a un solo Re(0) aumenta -2 log L en más de 3,84.
- Un par que no converge cuenta como fallo: orden errado, o diferencia falsa.
El encargo solo tenía B mayor que A. Se agregó A mayor que B cuando el tiempo entre contagios es distinto, porque es
el caso en que un gamma común puede invertir el orden.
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
from scipy.optimize import minimize

from ajuste import NOMBRES, PASOS_POR_SEMANA, UMBRAL, a_caja, ajustar, de_caja, desviacion
from sir import contagios_semanales_rapido

SALIDA = Path(__file__).resolve().parents[1] / "resultados" / "simulado"
SEMILLA, N, SEMANAS, ARRANQUES, PROCESOS = 2026, 100_000, 104, 5, 8
K, I0 = 0.2, 10.0
DIAS_B = 17.3
DIAS_FIJOS = (12.0, 17.3, 30.0)
ORDEN_MINIMO, FALSAS_MAXIMO = 90, 10      # criterios del encargo, en %

B_MAYOR = [(1.5, 1.5), (1.5, 1.65), (1.5, 1.8)]
A_MAYOR = [(1.65, 1.5), (1.8, 1.5)]
ESCENARIOS = [(dias_a, re_a, re_b, casos) for dias_a in (17.3, 23.0, 30.0)
              for re_a, re_b in B_MAYOR + (A_MAYOR if dias_a != DIAS_B else []) for casos in (100, 500)]


def curva(re0, dias):
    g = 7 / dias
    return contagios_semanales_rapido(re0 * g, g, I0, N, SEMANAS, PASOS_POR_SEMANA)


def simular(re0, dias, esperados, rng):
    x = curva(re0, dias)
    mu = esperados / x.sum() * x
    return rng.negative_binomial(1 / K, 1 / (1 + K * mu))


def ajuste_comun(ua, ub, casos_a, casos_b, u_dias):
    """Mínimo de D_A + D_B con un solo Re(0). Variables: Re; rho, k, I0 de A; rho, k, I0 de B."""
    def d(re, resto, casos):
        return desviacion(de_caja([re, u_dias, *resto]), casos, N)

    def f(v):
        return d(v[0], v[1:4], casos_a) + d(v[0], v[4:7], casos_b)

    def gradiente(v, h=1e-5):
        g = np.empty(7)
        for i in range(7):
            a, b = v.copy(), v.copy()
            a[i], b[i] = max(v[i] - h, 0.0), min(v[i] + h, 1.0)
            dif = 0.0
            if i < 4:
                dif += d(b[0], b[1:4], casos_a) - d(a[0], a[1:4], casos_a)
            if i == 0 or i > 3:
                dif += d(b[0], b[4:7], casos_b) - d(a[0], a[4:7], casos_b)
            g[i] = dif / (b[i] - a[i])
        return g

    # Un solo arranque, desde el punto medio: en el piloto dio lo mismo que tres (ver el reporte del encargo 04).
    inicio = np.concatenate([[(ua[0] + ub[0]) / 2], ua[2:], ub[2:]])
    r = minimize(f, inicio, jac=gradiente, method="L-BFGS-B", bounds=[(0, 1)] * 7,
                 options={"maxiter": 500, "ftol": 1e-11, "gtol": 1e-4})
    return float(r.fun)


def un_par(tarea):
    e, s = tarea
    dias_a, re_a, re_b, esperados = ESCENARIOS[e]
    rng = np.random.default_rng([SEMILLA, 6, e, s])
    datos = [simular(re_a, dias_a, esperados, rng), simular(re_b, DIAS_B, esperados, rng)]
    arranques = rng.random((2, ARRANQUES, 5))
    filas = []
    for dias in DIAS_FIJOS:
        u_dias = float(a_caja([1.0, dias, 0.01, 0.1, 10.0])[1]) if dias <= 21 else None
        # La caja de ajuste.py llega a 21 días; fuera de ella se extrapola la misma escala logarítmica.
        if u_dias is None:
            u_dias = float(np.log(dias / 2.0) / np.log(21.0 / 2.0))
        zonas = []
        for casos, u0s in zip(datos, arranques):
            res = [ajustar(u0, casos, N, "L-BFGS-B", {1: u_dias}) for u0 in u0s]
            u, d, _, _ = min(res, key=lambda r: r[1])
            zonas.append((u, d, sum(r[1] < d + 0.1 for r in res)))
        (ua, da, ca), (ub, db, cb) = zonas
        pa, pb = de_caja(ua), de_caja(ub)
        assert abs(pa[1] / dias - 1) < 1e-9
        comun = ajuste_comun(ua, ub, *datos, u_dias)
        aumento = comun - da - db
        converge = ca >= 2 and cb >= 2 and aumento > -0.1
        filas.append({"escenario": e, "dias_A": dias_a, "dias_B": DIAS_B, "Re_A": re_a, "Re_B": re_b, "casos_esperados": esperados,
                      "dias_fijado": dias, "par": s, "casos_A": int(datos[0].sum()), "casos_B": int(datos[1].sum()),
                      "Re_A_estimado": pa[0], "Re_B_estimado": pb[0], "aumento_D": aumento, "converge": converge,
                      "hay_diferencia": bool(aumento > UMBRAL), "A_mayor_estimado": bool(pa[0] > pb[0])})
    return filas


def resumir(pares):
    filas = []
    claves = ["escenario", "dias_A", "dias_B", "Re_A", "Re_B", "casos_esperados", "dias_fijado"]
    for c, g in pares.groupby(claves, sort=False):
        f = dict(zip(claves, c))
        ok = g[g["converge"]]
        f |= {"pares": len(g), "no_convergen": int((~g["converge"]).sum()), "Re_A_mediana": ok["Re_A_estimado"].median(),
              "Re_B_mediana": ok["Re_B_estimado"].median(), "declara_diferencia_%": 100 * (g["hay_diferencia"] & g["converge"]).mean()}
        if f["Re_A"] == f["Re_B"]:
            f["diferencia_falsa_%"] = 100 * (g["hay_diferencia"] | ~g["converge"]).mean()
            f["cumple"] = f["diferencia_falsa_%"] <= FALSAS_MAXIMO
        else:
            bien = g["converge"] & (g["A_mayor_estimado"] == (f["Re_A"] > f["Re_B"]))
            f["orden_bien_%"] = 100 * bien.mean()
            f["diferencia_al_reves_%"] = 100 * (g["converge"] & g["hay_diferencia"] & ~bien).mean()
            f["cumple"] = f["orden_bien_%"] >= ORDEN_MINIMO
        filas.append(f)
    return pd.DataFrame(filas)


def figura(tabla, ruta, n):
    fig, ejes = plt.subplots(1, 2, figsize=(11, 4.8), sharey=True)
    colores = {12.0: "#257de0", 17.3: "#f47230", 30.0: "#00b894"}
    nombres = {1: "A transmite más", 0: "iguales", -1: "B transmite más"}
    for ax, casos in zip(ejes, (100, 500)):
        t = tabla[tabla["casos_esperados"] == casos].reset_index(drop=True)
        grupos = list(t.groupby("escenario", sort=False))
        for y, (_, g) in enumerate(grupos):
            for j, (_, f) in enumerate(g.iterrows()):
                verdad = f["Re_A"] / f["Re_B"]
                ax.plot(f["Re_A_mediana"] / f["Re_B_mediana"], y + (j - 1) * 0.2, "osD"[j], color=colores[f["dias_fijado"]], ms=7,
                        mec="white", mew=0.8, label=f"γ fijado en {f['dias_fijado']:g} días".replace(".", ",") if y == 0 else None)
            ax.plot([verdad, verdad], [y - 0.35, y + 0.35], color="#191919", lw=2, label="valor verdadero" if y == 0 else None)
        ax.axvline(1, color="#666666", lw=1, ls="--")
        ax.set_yticks(range(len(grupos)), [f"A {g['dias_A'].iloc[0]:g} d · {nombres[int(np.sign(g['Re_A'].iloc[0] - g['Re_B'].iloc[0]))]}"
                                           f" ({g['Re_A'].iloc[0]:g} y {g['Re_B'].iloc[0]:g})".replace(".", ",") for _, g in grupos])
        ax.set_title(f"{casos} casos por zona", loc="left", fontsize=10, color="#191919")
        ax.set_xlabel("Re(0) de A dividido por el de B")
        ax.grid(True, axis="x", color="#e6e6e6", lw=0.6)
        ax.tick_params(colors="#666666", length=0)
        for lado in ax.spines.values():
            lado.set_visible(False)
    ejes[0].invert_yaxis()
    manijas, textos = ejes[0].get_legend_handles_labels()
    fig.legend(manijas, textos, loc="lower center", ncol=4, frameon=False, fontsize=9)
    fig.suptitle(f"A fresca, B cálida (17,3 días) · medianas de {n} pares simulados · a la izquierda de 1, B parece transmitir más",
                 x=0.01, ha="left", fontsize=10, color="#191919")
    fig.tight_layout(rect=(0, 0.06, 1, 1))
    fig.savefig(ruta, dpi=160)
    plt.close(fig)


def main():
    piloto = "--piloto" in sys.argv
    n = 4 if piloto else 100
    prefijo = "06_piloto_" if piloto else "06_"
    tareas = [(e, s) for s in range(n) for e in range(len(ESCENARIOS))]
    inicio = time.perf_counter()
    filas = []
    with Pool(PROCESOS) as pool:
        for hechas, r in enumerate(pool.imap_unordered(un_par, tareas, chunksize=1), 1):
            filas += r
            if hechas % 260 == 0:
                print(f"{hechas}/{len(tareas)} pares, {(time.perf_counter() - inicio) / 60:.1f} min", flush=True)
    pares = pd.DataFrame(filas).sort_values(["escenario", "dias_fijado", "par"]).reset_index(drop=True)
    tabla = resumir(pares)
    pares.to_csv(SALIDA / f"{prefijo}pares.csv", index=False)
    tabla.to_csv(SALIDA / f"{prefijo}resumen.csv", index=False)
    completo = {f"Re={re:g}, {d:g} dias": float(curva(re, d).sum() / contagios_semanales_rapido(
        re * 7 / d, 7 / d, I0, N, 600, PASOS_POR_SEMANA).sum()) for d in (17.3, 23.0, 30.0) for re in (1.5, 1.65, 1.8)}
    meta = {"simulado": True, "semilla": SEMILLA, "pares_por_combinacion": n, "semanas": SEMANAS, "N": N, "k": K, "I0": I0,
            "criterios": {"orden_bien_% >=": ORDEN_MINIMO, "diferencia_falsa_% <=": FALSAS_MAXIMO},
            "fraccion_del_brote_dentro_de_las_semanas": completo, "ajustes": len(pares),
            "no_convergen": int((~pares["converge"]).sum())}
    (SALIDA / f"{prefijo}resumen.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    figura(tabla, SALIDA / f"{prefijo}orden_zonas.png", n)
    pd.set_option("display.width", 250, "display.max_columns", 30)
    print(json.dumps(completo))
    print(tabla.drop(columns=["escenario", "dias_B", "pares"]).round(2).to_string(index=False))
    print(f"Total: {(time.perf_counter() - inicio) / 60:.1f} min")


if __name__ == "__main__":
    main()
