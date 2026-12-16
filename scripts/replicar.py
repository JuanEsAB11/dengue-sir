"""Comprobación corta: repite una muestra de cada prueba simulada y la compara con los resultados guardados en resultados/simulado/.

No cambia ningún resultado guardado. No usa datos reales ni internet.

Uso:
    python scripts/replicar.py           todas las pruebas, con una muestra
    python scripts/replicar.py 07 11     solo esas
Qué compara: las decisiones (converge, hay diferencia, el intervalo contiene el valor verdadero) deben ser iguales, y los números
principales deben coincidir con un error relativo menor que TOLERANCIA. Pequeñas diferencias entre computadores son normales.
Termina con código 0 si todo coincide y 1 si algo no.
"""
import importlib
import json
import subprocess
import sys
import tempfile
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

GUARDADOS = Path(__file__).resolve().parents[1] / "resultados" / "simulado"
TOLERANCIA, PROCESOS = 1e-3, 4
MODULOS = {"03": "03_error_rk4", "04": "04_ajuste_prueba", "05": "05_tamano_brote", "06": "06_orden_zonas",
           "07": "07_gamma_por_zona", "08": "08_crecimiento", "11": "11_rangos_caldas", "12": "12_corte_brote", "14": "14_prueba_ajuste"}
QUE_ES = {"03": "error del RK4 y verosimilitud", "04": "ajuste de un brote y sus perfiles", "05": "cuántos casos hacen falta",
          "06": "orden de las zonas con un γ común", "07": "Re(0) con un γ por zona", "08": "velocidad de crecimiento",
          "11": "lo mismo con los rangos de Caldas", "12": "brote cortado en el 20 % del pico",
          "14": "el programa de ajuste, con brotes del tamaño del real"}
# archivo guardado, columnas que identifican cada fila, números que se comparan, decisiones que se comparan
TABLAS = {
    "05": ("05_series.csv", ["escenario", "gamma", "serie"], ["Re0"], ["converge", "contiene_verdad"]),
    "06": ("06_pares.csv", ["escenario", "dias_fijado", "par"], ["Re_A_estimado", "Re_B_estimado", "aumento_D"], ["converge", "hay_diferencia"]),
    "07": ("07_pares.csv", ["escenario", "par"], ["Re_A_estimado", "Re_A_bajo", "Re_A_alto", "Re_B_estimado", "Re_B_bajo", "Re_B_alto", "aumento"],
           ["converge", "hay_diferencia", "Re_A_dentro", "Re_B_dentro"]),
    "08": ("08_pares.csv", ["escenario", "par"], ["r_A_estimada", "r_A_bajo", "r_A_alto", "r_B_estimada", "r_B_bajo", "r_B_alto", "aumento"],
           ["converge", "hay_diferencia", "r_A_dentro", "r_B_dentro"]),
}
TABLAS["12"] = ("12_pares.csv", ["limite_I0", "escenario", "par"], ["Re_A_estimado", "Re_B_estimado", "r_A_estimada", "r_B_estimada", "aumento_Re", "aumento_r"],
                ["acepta_la_regla", "converge", "dif_Re", "dif_r"])
TABLAS["14"] = ("13_pares.csv", ["escenario", "par"], ["Re_A_estimado", "Re_B_estimado", "r_A_estimado", "r_B_estimado", "sube_Re", "sube_r"],
                ["acepta_la_regla", "converge", "dif_Re", "dif_r", "valido_A", "valido_B"])
TABLAS["11 Re"] = ("11_Re_pares.csv", *TABLAS["07"][1:])
TABLAS["11 r"] = ("11_r_pares.csv", *TABLAS["08"][1:3], ["converge", "r_A_dentro", "r_B_dentro"])


def una(tarea):
    """Se importa el módulo dentro del proceso: 11 cambia la configuración de 06, 07 y 08, y no deben mezclarse."""
    cual, args = tarea
    m = importlib.import_module(MODULOS[cual])
    r = (m.una_serie if cual == "05" else m.un_par)(args)
    if cual == "11":
        return f"11 {r[0]}", [r[1]]
    return cual, r if isinstance(r, list) else [r]


def muestra(cual):
    """Un par o serie de cada caso, repartidos entre los 100."""
    m = importlib.import_module(MODULOS[cual])
    if cual == "11":
        return [(cual, (c, e, m.PRIMER_PAR + 7 * e % 100)) for e in range(len(m.z07.ESCENARIOS)) for c in ("Re", "r")]
    if cual == "12":
        return [(cual, ("10 % de N", e, 7 * e % 100)) for e in range(len(m.ESCENARIOS))]
    return [(cual, (e, 7 * e % 100)) for e in range(len(m.ESCENARIOS))]


def comparar_tabla(clave, filas):
    archivo, ids, numeros, decisiones = TABLAS[clave]
    viejo = pd.read_csv(GUARDADOS / archivo)
    t = pd.DataFrame(filas).merge(viejo, on=ids, suffixes=("", "_guardado"), validate="one_to_one")
    if len(t) != len(filas):
        return f"{len(filas) - len(t)} filas no están en {archivo}", False
    # «aumento» puede ser casi cero, así que el error se mide frente a 1 como mínimo
    dif = max(float(((t[c] - t[f"{c}_guardado"]).abs() / t[f"{c}_guardado"].abs().clip(lower=1 if "aumento" in c or "sube" in c else 1e-9)).max()) for c in numeros)
    distintas = int(sum((t[c].astype(bool) != t[f"{c}_guardado"].astype(bool)).sum() for c in decisiones))
    return f"{len(t)} filas, {distintas} decisiones distintas, diferencia máxima {dif:.0e}", distintas == 0 and dif < TOLERANCIA


def numeros_de(x, ruta=""):
    if isinstance(x, dict):
        return {k: v for c, y in x.items() for k, v in numeros_de(y, f"{ruta}/{c}").items()}
    if isinstance(x, list):
        return {k: v for c, y in enumerate(x) for k, v in numeros_de(y, f"{ruta}/{c}").items()}
    return {ruta: x} if isinstance(x, (int, float)) else {}


def completa(cual):
    """03 y 04 son cortas: se corren enteras en una carpeta temporal y se compara su resumen."""
    m = importlib.import_module(MODULOS[cual])
    with tempfile.TemporaryDirectory() as d:
        m.SALIDA = Path(d)
        salida, sys.stdout = sys.stdout, open(Path(d) / "pantalla.txt", "w", encoding="utf-8")
        try:
            m.main()
        finally:
            sys.stdout.close()
            sys.stdout = salida
        nuevo = numeros_de(json.loads((Path(d) / f"{cual}_resumen.json").read_text(encoding="utf-8")))
    viejo = numeros_de(json.loads((GUARDADOS / f"{cual}_resumen.json").read_text(encoding="utf-8")))
    if nuevo.keys() != viejo.keys():
        return "el resumen no tiene los mismos campos", False
    # Los errores del orden del redondeo (menos de 1e-6) no se comparan en términos relativos.
    dif = max(abs(nuevo[k] - v) / max(abs(v), 1e-3) for k, v in viejo.items())
    return f"{len(viejo)} números, diferencia máxima {dif:.0e}", dif < TOLERANCIA


def prueba(cual):
    if cual in ("03", "04"):
        return [completa(cual)]
    grupos = {}
    with Pool(PROCESOS) as pool:
        for clave, filas in pool.imap_unordered(una, muestra(cual), chunksize=1):
            grupos.setdefault(clave, []).extend(filas)
    return [comparar_tabla(c, f) for c, f in sorted(grupos.items())]


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) == 3 and sys.argv[1] == "--una":
        res = prueba(sys.argv[2])
        print("; ".join(r[0] for r in res))
        sys.exit(0 if all(r[1] for r in res) else 1)
    pedidas = sys.argv[1:] or list(MODULOS)
    if not set(pedidas) <= set(MODULOS):
        sys.exit(f"Pruebas posibles: {', '.join(MODULOS)}")
    inicio, fallas = time.perf_counter(), 0
    for c in pedidas:
        t = time.perf_counter()
        r = subprocess.run([sys.executable, __file__, "--una", c], capture_output=True, text=True, encoding="utf-8")
        bien = r.returncode == 0
        fallas += not bien
        print(f"{'COINCIDE   ' if bien else 'NO COINCIDE'} {c} · {QUE_ES[c]} · {(r.stdout.strip() or r.stderr.strip())[-400:]} · "
              f"{time.perf_counter() - t:.0f} s", flush=True)
    print(f"\n{len(pedidas) - fallas} de {len(pedidas)} pruebas coinciden. Tiempo: {(time.perf_counter() - inicio) / 60:.1f} min")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
