"""¿Son creíbles las fechas de cada archivo? Compara la fecha de inicio de síntomas con la de notificación y con la semana del archivo.

Solo mira registros de Caldas de 210 y 220, y solo muestra conteos y formatos (cada cifra se cambia por 9 y cada letra por a).
Uso: python scripts/01b_revisar_fechas.py      Salida: resultados/calidad_fechas.csv y datos/procesados/formatos.json
"""
import contextlib
import importlib
import json
import re
import sys
from collections import Counter, defaultdict

import pandas as pd

a = importlib.import_module("01_agregar")


def formato(v):
    s = "vacío" if v is None or str(v).strip() == "" else re.sub(r"[^\W\d_]", "a", re.sub(r"\d", "9", str(v).strip()))[:25]
    return f"{type(v).__name__}:{s}"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    formatos, anios = Counter(), defaultdict(Counter)
    try:
        for ruta in sorted(a.ENTRADA.glob("*.xlsx")):
            with contextlib.closing(a.tablas(ruta)) as hojas:
                for hoja, encabezado, filas in hojas:
                    if not any(encabezado):
                        continue
                    nombres, lugar = a.ubicar(ruta.name, encabezado)
                    i_sem, i_not, c = nombres.index("semana"), nombres.index("fec_not"), anios[int(ruta.name[6:10])]
                    for f in filas:
                        if not f or len(f) <= max(*lugar.values(), i_sem, i_not) or a.texto(f[lugar["dpto"]]).zfill(2) != a.DEPARTAMENTO:
                            continue
                        c["registros"] += 1
                        mun = a.municipio(f[lugar["dpto"]], f[lugar["mun"]])
                        c["sin_municipio"] += mun is None or not mun.startswith(a.DEPARTAMENTO) or mun.endswith("000")
                        sintomas, aviso, semana = a.fecha(f[lugar["inicio_sintomas"]]), a.fecha(f[i_not]), a.texto(f[i_sem])
                        formatos[formato(f[lugar["inicio_sintomas"]])] += 1
                        if sintomas is None or aviso is None or not semana.isdigit():
                            c["sin_algun_dato"] += 1
                            continue
                        demora = (aviso - sintomas).days
                        c["notificado_antes_de_los_sintomas"] += demora < 0
                        c["notificado_mas_de_30_dias_despues"] += demora > 30
                        c["semana_igual_a_la_de_sintomas"] += int(semana) == a.semana_epi(a.domingo(sintomas))[1]
                        d = (a.semana_epi(a.domingo(aviso))[1] - int(semana)) % 52
                        c["semana_de_0_a_4_antes_de_notificar"] += d <= 4
    except Exception as e:      # sin el mensaje original, que podría mostrar contenido
        sys.exit(f"SE DETUVO: {type(e).__name__}")
    (a.SALIDA.parent / "formatos.json").write_text(json.dumps(dict(formatos), indent=1, ensure_ascii=False), encoding="utf-8")
    t = pd.DataFrame.from_dict(anios, orient="index").fillna(0).astype(int).rename_axis("anio_archivo").sort_index()
    t.to_csv(a.RAIZ / "resultados" / "calidad_fechas.csv")
    pd.set_option("display.width", 250, "display.max_columns", 20)
    print(t.to_string(), dict(formatos))


if __name__ == "__main__":
    main()
