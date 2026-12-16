"""Repite las pruebas 07 (Re(0)) y 08 (velocidad) con la información previa de las zonas de Caldas. Encargo 05, parte A.

Zona A: media (fresca), 18 a 45 días. Zona B: baja (cálida), 13 a 23 días. Tiempos verdaderos en A: 23, 30 y 40 días.
Cambia frente a 07 y 08:
- series simuladas nuevas (pares 1000 en adelante), no vistas al escoger el límite de 6,63 para la velocidad;
- 208 semanas en vez de 104, porque con 40 días el brote completo no cabe en 104.
Criterios, los mismos: cobertura >= 90 %, diferencia falsa <= 10 %, diferencia al revés <= 5 %. Para la velocidad se usa el límite
de docs/REGLA_DE_DECISION.md (6,63), y se informa también con 3,84.

Cada par terminado se guarda en datos/procesados/11_parcial.jsonl (fuera de git). Si la corrida se corta, al lanzarla de nuevo sigue
desde ahí.

Uso: python scripts/11_rangos_caldas.py [--piloto]      Salida: resultados/simulado/11_*
"""
import importlib
import json
import sys
import time
from multiprocessing import Pool

import numpy as np
import pandas as pd

z06 = importlib.import_module("06_orden_zonas")
z07 = importlib.import_module("07_gamma_por_zona")
# Estos cambios van a nivel de módulo para que también los apliquen los procesos hijos.
z06.SEMANAS = 208
z07.RANGOS = {"A": (18.0, 45.0), "B": (13.0, 23.0)}
z07.PREVIA = {z: (np.log(a * b) / 2, np.log(b / a) / (2 * 1.959964)) for z, (a, b) in z07.RANGOS.items()}
z07.ESCENARIOS = [(d, a, b, n) for d in (23.0, 30.0, 40.0)
                  for a, b in ((1.5, 1.5), (1.5, 1.65), (1.5, 1.8), (1.65, 1.5), (1.8, 1.5),
                               (1 + 0.5 * d / z06.DIAS_B, 1.5)) for n in (100, 500)]      # el último: igual velocidad en las dos zonas
z07.CAJA[1] = (z07.u_dias(5.0), z07.u_dias(120.0))
z08 = importlib.import_module("08_crecimiento")
importlib.import_module("rapido").instalar(z08)      # los mismos ajustes, con Q y su gradiente compilados
LIMITE_R, PRIMER_PAR, PROCESOS = 6.63, 1000, 4
FIRMA = json.dumps({"rangos": z07.RANGOS, "escenarios": z07.ESCENARIOS, "semanas": z06.SEMANAS, "semilla": z07.SEMILLA, "calculo": "rapido"})


def leer_parcial(ruta):
    """Resultados ya guardados. La primera línea dice con qué configuración se hicieron; si es otra, se detiene."""
    if not ruta.exists():
        ruta.write_text(FIRMA + "\n", encoding="utf-8")
        return {}
    lineas = ruta.read_text(encoding="utf-8").split("\n")
    if lineas[0] != FIRMA:
        raise SystemExit(f"{ruta} es de otra configuración: muévelo a _papelera/ y vuelve a empezar")
    hechos = {}
    for x in lineas[1:-1]:      # lo que sigue al último salto de línea es una línea cortada a medias
        c, f = json.loads(x)
        hechos[c, f["escenario"], f["par"]] = f
    ruta.write_text("\n".join([FIRMA] + [json.dumps([k[0], f]) for k, f in hechos.items()]) + "\n", encoding="utf-8")
    return hechos


def un_par(tarea):
    cual, e, s = tarea
    return cual, (z07 if cual == "Re" else z08).un_par((e, s))


def main():
    assert z08.ESCENARIOS is z07.ESCENARIOS and z08.CAJA is z07.CAJA
    piloto = "--piloto" in sys.argv
    n, prefijo = (4, "11_piloto_") if piloto else (100, "11_")
    tareas = [(c, e, PRIMER_PAR + s) for s in range(n) for e in range(len(z07.ESCENARIOS)) for c in ("Re", "r")]
    inicio, parcial = time.perf_counter(), z07.SALIDA.parents[1] / "datos" / "procesados" / f"{prefijo}parcial.jsonl"
    hechos = leer_parcial(parcial)
    faltan = [x for x in tareas if x not in hechos]
    print(f"{len(tareas) - len(faltan)} ya hechas, faltan {len(faltan)}", flush=True)
    with open(parcial, "a", encoding="utf-8") as archivo, Pool(PROCESOS) as pool:
        for i, (c, f) in enumerate(pool.imap_unordered(un_par, faltan, chunksize=1), 1):
            archivo.write(json.dumps([c, f], default=lambda o: o.item()) + "\n")
            archivo.flush()
            hechos[c, f["escenario"], f["par"]] = f
            if i % 600 == 0:
                print(f"{i}/{len(faltan)}, {(time.perf_counter() - inicio) / 60:.1f} min", flush=True)
    filas = {c: [hechos[x] for x in tareas if x[0] == c] for c in ("Re", "r")}
    meta = {"simulado": True, "semilla": z07.SEMILLA, "pares_por_caso": n, "semanas": z06.SEMANAS, "rangos_dias_95%": z07.RANGOS,
            "limite_velocidad": LIMITE_R, "fraccion_del_brote_mas_lento_dentro": float(
                z06.curva(1.5, 40.0).sum() / z06.contagios_semanales_rapido(1.5 * 7 / 40, 7 / 40, z06.I0, z06.N, 900, z06.PASOS_POR_SEMANA).sum())}
    pd.set_option("display.width", 260, "display.max_columns", 40)
    for c, modulo in (("Re", z07), ("r", z08)):
        p = pd.DataFrame(filas[c]).sort_values(["escenario", "par"]).reset_index(drop=True)
        if c == "r":
            p["hay_diferencia_3.84"] = p["hay_diferencia"]
            p["hay_diferencia"] = p["aumento"] > LIMITE_R
        t = modulo.resumir(p)
        if c == "r":
            q = p.assign(bien=p["A_mayor_estimada"] == (p["r_A"] > p["r_B"]))
            t["detecta_con_3.84_%"] = [100 * (g["hay_diferencia_3.84"] & g["converge"] & g["bien"]).mean() for _, g in q.groupby("escenario")]
            t["declara_con_3.84_%"] = [100 * (g["hay_diferencia_3.84"] | ~g["converge"]).mean() for _, g in q.groupby("escenario")]
        p.to_csv(z07.SALIDA / f"{prefijo}{c}_pares.csv", index=False)
        t.to_csv(z07.SALIDA / f"{prefijo}{c}_resumen.csv", index=False)
        meta[c] = {"casos_que_cumplen": int(t["cumple"].sum()), "casos": len(t), "no_convergen": int((~p["converge"]).sum()),
                   "peor_cobertura_%": float(t[["cobertura_A_%", "cobertura_B_%"]].min().min()),
                   "peor_al_reves_%": float(t["al_reves_%"].max())}
        if "diferencia_falsa_%" in t:
            meta[c]["peor_diferencia_falsa_%"] = float(t["diferencia_falsa_%"].max())
        print(t.drop(columns=["escenario", "dias_B", "pares"]).round(3).to_string(index=False))
    (z07.SALIDA / f"{prefijo}resumen.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(meta, ensure_ascii=False))
    print(f"Total: {(time.perf_counter() - inicio) / 60:.1f} min")


if __name__ == "__main__":
    main()
