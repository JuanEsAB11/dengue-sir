"""Repite los hallazgos medios del testigo sobre el encargo 06. Hecho DESPUÉS de ver el resultado: no cambia la regla ni la comparación principal.

Con los casos de 2024 (resultados/revision_2024.csv):
- cuánto depende la diferencia de las primeras y de las últimas semanas del brote.
Con casos simulados (resultados/simulado/15_*):
- el tiempo entre contagios de la zona baja no está en el centro de su información previa: 13, 17,3 y 23 días. Las dos zonas con Re(0) = 1,5;
- las dos zonas transmiten igual (Re(0) = 1,8 y 20 días, dentro de los dos rangos), pero en olas: dos en la zona media, separadas 18 semanas, y en
  la baja una, o dos separadas 10. El brote se corta con la regla.

Uso: python scripts/15_revision_testigo.py [--piloto]
"""
import importlib
import json
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

t14 = importlib.import_module("14_prueba_ajuste")
m13, m12, b09 = t14.m13, t14.m12, t14.b09
RESULTADOS = m13.RAIZ / "resultados"
DIAS_BAJA = (13.0, 17.3, 23.0)
# Los números desde 100 dan series nuevas, distintas de las de 14_prueba_ajuste.py.
TIEMPOS = {100 + i: (da, 1.5, 1.5, 8, 0.2, db) for i, (da, db) in enumerate((a, b) for a in (23.0, 30.0, 40.0) for b in DIAS_BAJA)}
OLAS = {200: (18, 0), 201: (18, 10)}      # semanas entre las olas de la media y entre las de la baja


def con_olas(e, s):
    rng = np.random.default_rng([2026, 18, e, s])
    series = {}
    for l, sep in zip("AB", OLAS[e]):
        # las dos zonas, centradas en la misma fecha
        x = sum(m12.brote(1.8, 20.0, m12.PICO_B + d)[0] for d in (-(sep // 2), sep - sep // 2))
        series[l] = t14.negbin(1.1 * t14.CASOS[l] * x / x.sum(), 0.1, rng)
    b = b09.buscar(pd.DataFrame({"media": series["A"].astype(float), "baja": series["B"].astype(float)}, index=m12.FECHAS))
    b = b[b["elegido"]]
    fila = {"caso": e, "olas_media": OLAS[e][0], "olas_baja": OLAS[e][1], "par": s, "acepta_la_regla": len(b) == 1}
    if not len(b):
        return fila
    i, j = m12.FECHAS.get_loc(b["inicio"].iloc[0]), m12.FECHAS.get_loc(b["fin"].iloc[0])
    c = {l: series[l][i:j + 1] for l in "AB"}
    f = {l: m13.ajustar_zona(c[l], q, np.random.default_rng([2026, 19, e, s, n]), con_intervalos=False, **t14.MENOS)
         for n, (l, q) in enumerate((("A", "media"), ("B", "baja")))}
    sube = m13.comparar(f["A"], f["B"], c["A"], c["B"])
    return fila | {"semanas": j - i + 1, "validos": f["A"]["valido"] and f["B"]["valido"], "dif_Re": sube["Re"] > m13.UMBRAL, "dif_r": sube["r"] > m13.LIMITE_R,
                   "media_mas_rapida": f["A"]["r"] > f["B"]["r"], "autocorrelacion_A": f["A"]["autocorrelacion"], "autocorrelacion_B": f["B"]["autocorrelacion"]}


def tarea(t):
    e, s = t
    if e >= 200:
        return "olas", con_olas(e, s)
    t14.ESCENARIOS, t14.DIAS_B = {k: v[:5] for k, v in TIEMPOS.items()}, TIEMPOS[e][5]
    return "tiempos", t14.un_par((e, s)) | {"dias_B": TIEMPOS[e][5]}


def brote_2024():
    z, b, _ = m13.leer(RESULTADOS)
    i, j = z.index.get_loc(b["inicio"]), z.index.get_loc(b["fin"])
    filas = []
    for nombre, a, c in [("completo", i, j), ("sin la primera semana", i + 1, j)] + [(f"sin las últimas {k}", i, j - k) for k in (1, 2, 3, 4)]:
        casos = {q: z[q].iloc[a:c + 1].to_numpy(dtype=np.int64) for q in m13.LETRA}
        f = {q: m13.ajustar_zona(casos[q], q, np.random.default_rng([m13.SEMILLA, n])) for n, q in enumerate(m13.LETRA)}
        s = m13.comparar(f["media"], f["baja"], casos["media"], casos["baja"])
        filas.append({"tramo": nombre, "inicio": z.index[a].date(), "fin": z.index[c].date(), **{f"{k}_{q}": f[q][k] for k in ("Re", "r") for q in m13.LETRA},
                      "sube_Q_Re": s["Re"], "sube_Q_r": s["r"], "validos": f["media"]["valido"] and f["baja"]["valido"]})
    return pd.DataFrame(filas)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    piloto = "--piloto" in sys.argv
    n, inicio = 4 if piloto else 200, time.perf_counter()
    t = brote_2024()
    res = {"tiempos": [], "olas": []}
    with Pool(4) as pool:
        for k, f in pool.imap_unordered(tarea, [(e, s) for s in range(n) for e in (*TIEMPOS, *OLAS)], chunksize=1):
            res[k].append(f)
    p = pd.DataFrame(res["tiempos"]).sort_values(["escenario", "par"])
    o = pd.DataFrame(res["olas"]).sort_values(["caso", "par"])
    filas = []
    for (da, db), g in p[p["acepta_la_regla"]].groupby(["dias_A", "dias_B"]):
        ok = g["converge"].astype(bool)
        filas.append({"dias_media": da, "dias_baja": db, "pares": len(g), "no_convergen": int((~ok).sum()),
                      **{f"cobertura_{m}_{l}_%": 100 * (g[f"{m}_{l}_dentro"].astype(bool) & ok).mean() for m in ("Re", "r") for l in "AB"},
                      "declara_diferencia_Re_%": 100 * (g["dif_Re"].astype(bool) | ~ok).mean()})
    rt = pd.DataFrame(filas)
    ro = o[o["acepta_la_regla"]].astype({k: float for k in ("validos", "dif_Re", "dif_r", "media_mas_rapida")}).groupby(["olas_media", "olas_baja"]).agg(
        pares=("par", "size"), semanas=("semanas", "median"), validos=("validos", "mean"), declara_Re=("dif_Re", "mean"), declara_r=("dif_r", "mean"),
        media_mas_rapida=("media_mas_rapida", "mean"), autocorrelacion_media=("autocorrelacion_A", "median"), autocorrelacion_baja=("autocorrelacion_B", "median")).reset_index()
    pd.set_option("display.width", 250, "display.max_columns", 30)
    for x in (t, rt, ro):
        print(x.round(3).to_string(index=False), "\n")
    if not piloto:
        t.to_csv(RESULTADOS / "revision_2024.csv", index=False)
        for k, x in (("tiempos", p), ("tiempos_resumen", rt), ("olas", o), ("olas_resumen", ro)):
            x.to_csv(t14.SALIDA / f"15_{k}.csv", index=False)
    print(f"Total: {(time.perf_counter() - inicio) / 60:.1f} min")


if __name__ == "__main__":
    main()
