"""Pruebas de 01_agregar.py y 09_elegir_brote.py con registros INVENTADOS y respuesta conocida. Encargo 05, parte B.

Todo se escribe en una carpeta temporal. No lee datos/crudos/ ni cambia resultados/.
Uso: python scripts/10_prueba_datos.py      Salida: resultados/simulado/10_pruebas.csv. Código 1 si alguna falla.
"""
import contextlib
import csv
import importlib
import io
import subprocess
import sys
import tempfile
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd

a01 = importlib.import_module("01_agregar")
b09 = importlib.import_module("09_elegir_brote")
RAIZ = Path(__file__).resolve().parents[1]
SECRETO = "VALORINVENTADO"
COLS = ["CONSECUTIVE", "COD_EVE", "FEC_NOT", "SEMANA", "ANO", "COD_DPTO_O", "COD_MUN_O", "TIP_CAS", "INI_SIN", "AJUSTE", "NOM_EVE"]
PRUEBAS = []


def prueba(f):
    PRUEBAS.append(f)
    return f


def registro(i, evento=210, anio=2014, dpto=17, mun=380, tipo=3, inicio="2014-06-03", ajuste=0):
    return [i, evento, "2014-06-10", 23, anio, dpto, mun, tipo, inicio, ajuste, "DENGUE INVENTADO"]


def guardar(ruta, filas, cols=COLS):
    if ruta.suffix == ".xlsx":
        libro = openpyxl.Workbook()
        for f in [cols, *filas]:
            libro.active.append(f)
        libro.save(ruta)
    else:
        with open(ruta, "w", encoding="latin-1", newline="") as s:
            csv.writer(s, delimiter=";").writerows([cols, *filas])


def agregar(archivos, cols=COLS):
    """Corre 01 sobre archivos inventados. Devuelve la tabla, los conteos y lo impreso; o el mensaje si se detuvo."""
    with tempfile.TemporaryDirectory() as d:
        entra = Path(d) / "entra"
        entra.mkdir()
        for nombre, filas in archivos.items():
            guardar(entra / nombre, filas, cols)
        salida, texto = Path(d) / "sale.csv", io.StringIO()
        try:
            with contextlib.redirect_stdout(texto):
                _, cuenta = a01.main(entra, salida)
        except a01.Detener as e:
            return None, None, f"{texto.getvalue()} {e}"
        return pd.read_csv(salida, dtype={"cod_mpio": str}), cuenta, texto.getvalue()


def suma(t, **filtro):
    for c, v in filtro.items():
        t = t[t[c] == v]
    return int(t["casos_210"].sum()), int(t["casos_220"].sum())


VACIO_220 = [registro(1, evento=220, dpto=5, mun=1)]      # hay archivo de 220, sin casos en Caldas


@prueba
def cuenta_por_municipio_semana_y_evento():
    t, _, _ = agregar({"210.xlsx": [registro(i) for i in range(5)] + [registro(9, mun=1, inicio=datetime(2014, 6, 8))],
                       "220.csv": [registro(i, evento="220", mun="380", inicio="07/06/2014") for i in range(2)]})
    return suma(t) == (6, 2) and suma(t, cod_mpio="17380", semana_inicia="2014-06-01") == (5, 2) \
        and suma(t, cod_mpio="17001", semana_inicia="2014-06-08") == (1, 0)


@prueba
def codigo_de_municipio_con_cinco_cifras():
    t, _, _ = agregar({"210.xlsx": [registro(1, mun=17380), registro(2, mun="17380", dpto="17")], "220.xlsx": VACIO_220})
    return suma(t, cod_mpio="17380") == (2, 0)


@prueba
def fechas_como_las_escribe_el_portal():
    """Día sin cero, hora y «a. m.», también con el espacio especial de Windows. Se prueba cada día de un año."""
    dias = [date(2014, 1, 5) + timedelta(days=i) for i in range(357)]
    filas = [registro(i, inicio=f"{d.day}/{d.month:02d}/{d.year} 12:00:00 a.{chr(160)}m.") for i, d in enumerate(dias)]
    t, c, _ = agregar({"210.xlsx": filas, "220.xlsx": VACIO_220})
    otros = all(a01.fecha(x) == date(2014, 6, 3) for x in ("3/6/2014", "03/06/2014", "2014-06-03T00:00:00", "2014-06-03 00:00:00", "3/06/2014 0:00"))
    s = t.groupby("semana_inicia")["casos_210"].sum()
    return c["de Caldas, contadas"] == 357 and set(s[s > 0]) == {7} and otros and a01.fecha("31/02/2014") is None


@prueba
def en_2013_manda_la_semana_y_en_los_demas_la_fecha():
    def fila(i, anio, semana, inicio):
        f = registro(i, anio=anio, inicio=inicio)
        f[COLS.index("SEMANA")] = semana
        return f
    t, c, _ = agregar({"210.xlsx": [fila(1, 2013, 1, "20/11/2013"), fila(2, 2013, "23", None), fila(3, 2013, 53, "3/06/2013"),
                                    fila(4, 2013, None, "3/06/2013"), fila(5, 2014, 40, "3/06/2014"), fila(6, 2014, 23, None)],
                       "220.xlsx": VACIO_220 + [registro(7, evento=220, anio=2013, dpto=5, mun=1)]})
    # 2013 no tiene semana 53: no se inventa una fecha. La semana 1 empezó el 30 de diciembre de 2012.
    con = t[t["casos_210"] > 0].groupby("semana_inicia")["casos_210"].sum().to_dict()
    return con == {"2012-12-30": 1, "2013-06-02": 1, "2014-06-01": 1} and c["de Caldas, fuera por no tener fecha o semana"] == 3 \
        and c["de Caldas, contadas por la columna semana"] == 2


@prueba
def fuera_lo_que_no_se_cuenta():
    t, c, _ = agregar({"210.xlsx": [registro(1), registro(2, dpto=5), registro(3, mun=None), registro(4, inicio=None), registro(5, ajuste=6),
                                    registro(6, ajuste="D"), registro(7, tipo=1), registro(8, evento=580)], "220.xlsx": VACIO_220})
    return suma(t) == (1, 0) and c["de otro departamento"] == 2 and c["de Caldas, fuera por tipo o ajuste"] == 3 and c["de otro evento"] == 1 \
        and c["de Caldas, fuera por no tener municipio"] == 1 and c["de Caldas, fuera por no tener fecha o semana"] == 1


@prueba
def repetidas_se_informan_y_no_se_quitan():
    t, c, _ = agregar({"210.xlsx": [registro(1), registro(2), registro(3, mun=1)], "220.xlsx": VACIO_220})
    return suma(t) == (3, 0) and c["de Caldas, repetidas (no se quitan)"] == 1


@prueba
def sin_archivo_queda_vacio_y_con_archivo_queda_cero():
    t, _, _ = agregar({"210.xlsx": [registro(1), registro(2, anio=2015, inicio="2015-06-02"), registro(3, anio=2016, inicio="2016-06-02")],
                       "220.xlsx": VACIO_220 + [registro(4, evento=220, anio=2016, dpto=5, mun=1)]})
    v = t.groupby("anio_epi")["casos_210"].agg(lambda s: s.isna().mean())
    return v.to_dict() == {2014: 0.0, 2015: 1.0, 2016: 0.0}


@prueba
def anio_de_53_semanas():
    t, _, _ = agregar({"210.xlsx": [registro(1, inicio="2014-12-31"), registro(2, anio=2015, inicio="2015-01-04")],
                       "220.xlsx": VACIO_220 + [registro(4, evento=220, anio=2015, dpto=5, mun=1)]})
    s = t.drop_duplicates("semana_inicia")
    return s.groupby("anio_epi").size().to_dict() == {2014: 53, 2015: 52} and suma(t, anio_epi=2014, semana_epi=53) == (1, 0) \
        and suma(t, anio_epi=2015, semana_epi=1) == (1, 0) and set(pd.to_datetime(s["semana_inicia"]).diff().dropna().dt.days) == {7}


@prueba
def columna_con_nombre_de_persona_detiene():
    bien = True
    for mala in ("PRI_NOM_", "SEG_APE_", "Nombres y apellidos", "NUM_IDE_", "Teléfono", "DIR_RES_", "correo"):
        t, _, m = agregar({"210.xlsx": [registro(1) + [SECRETO]]}, COLS + [mala])
        bien &= t is None and "identificar personas" in m and SECRETO not in m
    return bien


@prueba
def diccionario_real_de_2020():
    """Las columnas del archivo de 2020 según sivirep (R/dengue2020.R). El certificado de defunción se acepta, pero no se usa ni se muestra."""
    cols = """consecutive cod_eve fec_not semana ano cod_pre cod_sub edad uni_med nacionalidad nombre_nacionalidad sexo cod_pais_o cod_dpto_o
        cod_mun_o area ocupacion tip_ss cod_ase per_etn gru_pob nom_grupo estrato gp_discapa gp_desplaz gp_migrant gp_carcela gp_gestan sem_ges
        gp_indigen gp_pobicfb gp_mad_com gp_desmovi gp_psiquia gp_vic_vio gp_otros fuente cod_pais_r cod_dpto_r cod_mun_r cod_dpto_n cod_mun_n
        fec_con ini_sin tip_cas pac_hos fec_hos con_fin fec_def ajuste fecha_nto cer_def cbmte fec_arc_xl fec_aju fm_fuerza fm_unidad fm_grado
        confirmados consecutive_origen va_sispro estado_final_de_caso nom_est_f_caso nom_upgd pais_ocurrencia nombre_evento
        departamento_ocurrencia municipio_ocurrencia pais_residencia departamento_residencia municipio_residencia
        departamento_notificacion municipio_notificacion""".split()
    valores = {"cod_eve": 210, "ano": 2014, "cod_dpto_o": 17, "cod_mun_o": 380, "tip_cas": 3, "ini_sin": "2014-06-03", "ajuste": 3}
    filas = {"210.xlsx": [[{**valores, "cer_def": f"{SECRETO}{i}"}.get(c) for c in cols] for i in range(2)],
             "220.xlsx": [[{**valores, "cod_eve": 220, "cod_dpto_o": 5}.get(c) for c in cols]]}
    t, cuenta, m = agregar(filas, cols)
    # dos filas que solo cambian en el certificado cuentan como repetidas: prueba que no entra en la huella
    bien = suma(t, cod_mpio="17380") == (2, 0) and cuenta["de Caldas, repetidas (no se quitan)"] == 1 and SECRETO not in m
    antes, a01.AUTORIZADAS = a01.AUTORIZADAS, frozenset()
    try:
        t, _, m = agregar(filas, cols)
    finally:
        a01.AUTORIZADAS = antes
    return bien and t is None and "personas: cer_def." in m


@prueba
def avisa_si_una_hoja_llega_al_tope():
    antes, a01.TOPES = a01.TOPES, (3,)
    try:
        return "Puede estar cortado" in agregar({"210.xlsx": [registro(i) for i in range(3)], "220.xlsx": VACIO_220})[2]
    finally:
        a01.TOPES = antes


@prueba
def falta_una_columna_detiene():
    t, _, m = agregar({"210.xlsx": [registro(1)]}, [c if c != "INI_SIN" else "OTRA" for c in COLS])
    return t is None and "falta la columna" in m


@prueba
def ningun_mensaje_muestra_filas():
    raro = [registro(1, inicio=SECRETO), registro(2, mun=SECRETO), [SECRETO] * len(COLS), registro(3)[:-1] + [SECRETO], registro(4)]
    _, _, m = agregar({"210.xlsx": raro, "220.xlsx": VACIO_220})
    with tempfile.TemporaryDirectory() as d:      # un archivo dañado, corrido como lo correría una persona
        (Path(d) / "210.xlsx").write_text(SECRETO, encoding="utf-8")
        r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "01_agregar.py"), d, str(Path(d) / "s.csv")], capture_output=True)
    return SECRETO not in m and r.returncode == 1 and SECRETO.encode() not in r.stdout + r.stderr and b"SE DETUVO" in r.stderr


# ---- 09: series por zona hechas a mano. Las campanas son exactas, así que se sabe qué debe pasar.

def serie(brotes, semanas=400, inicio="2007-01-07"):
    """brotes: (semana del pico, casos en baja, casos en media[, ancho])."""
    w = np.arange(semanas)
    z = {"baja": np.zeros(semanas), "media": np.zeros(semanas)}
    for pico, *casos, ancho in [b if len(b) == 4 else (*b, 8.0) for b in brotes]:
        g = np.exp(-((w - pico) / ancho) ** 2 / 2)
        for q, n in zip(("baja", "media"), casos):
            c = np.floor(n * g / g.sum())
            c[pico] += n - c.sum()
            z[q] += c
    t = pd.DataFrame(z, index=pd.date_range(inicio, periods=semanas, freq="7D", name="semana_inicia"))
    return t.assign(alta=0.0)


def elegido(z):
    t = b09.buscar(z)
    return t, t[t["elegido"]]


def razon(t, texto):
    return len(t) == 1 and not t["cumple"].iloc[0] and texto in t["razones_para_quedar_fuera"].iloc[0]


@prueba
def un_brote_claro():
    z = serie([(100, 400, 600)])
    t, e = elegido(z)
    s = b09.suavizar(z["baja"] + z["media"])
    a, b = z.index.get_loc(e["inicio"].iloc[0]), z.index.get_loc(e["fin"].iloc[0])
    # el límite se comprueba aquí con la definición de la regla, sin usar la función del programa
    return len(t) == 1 and len(e) == 1 and s.iloc[a] < 0.2 * s.max() <= s.iloc[a + 1] and s.iloc[b] < 0.2 * s.max() <= s.iloc[b - 1]


@prueba
def dos_validos_gana_la_zona_con_menos_casos():
    t, e = elegido(serie([(100, 200, 2000), (250, 400, 600)]))
    return t["cumple"].sum() == 2 and e["pico"].iloc[0] == pd.Timestamp("2007-01-07") + timedelta(weeks=250)


@prueba
def empate_gana_el_mas_reciente():
    t, e = elegido(serie([(100, 400, 600), (250, 400, 600)]))
    return t["cumple"].sum() == 2 and e["pico"].iloc[0] == pd.Timestamp("2007-01-07") + timedelta(weeks=250)


@prueba
def noventa_y_nueve_no_y_cien_si():
    z = serie([(100, 300, 600)])
    ini, fin = elegido(z)[1][["inicio", "fin"]].iloc[0]
    res = []
    for n in (99, 100):
        y = z.copy()
        y.loc[y.index < ini, "baja"] = y.loc[y.index > fin, "baja"] = 0      # todos los casos de baja, dentro de las fechas
        dentro = (y.index >= ini) & (y.index <= fin)
        y.loc[dentro, "media"] += y.loc[dentro, "baja"]
        y["baja"] = 0.0
        g = np.exp(-((np.arange(len(y)) - 100) / 4) ** 2 / 2)
        c = np.floor(n * g / g.sum())
        c[100] += n - c.sum()
        y["baja"] = c
        y["media"] -= c
        res.append(elegido(y))
    (t99, _), (t100, e) = res
    return razon(t99, "la zona baja tiene menos de 100") and t99["casos_baja"].iloc[0] == 99 and len(e) == 1 and e["casos_baja"].iloc[0] == 100


@prueba
def cortado_al_final():
    return razon(elegido(serie([(100, 400, 600)], semanas=106))[0], "la serie se corta")


@prueba
def cortado_al_principio():
    return razon(elegido(serie([(5, 400, 600)]))[0], "la serie se corta")


@prueba
def toca_marzo_de_2020():
    pico = (date(2020, 2, 9) - date(2015, 1, 4)).days // 7
    antes = elegido(serie([(pico - 30, 400, 600)], inicio="2015-01-04"))[1]
    return razon(elegido(serie([(pico, 400, 600)], inicio="2015-01-04"))[0], "pandemia") and len(antes) == 1


@prueba
def semana_faltante():
    z = serie([(100, 400, 600)])
    z.iloc[104] = np.nan
    return not elegido(z)[0]["cumple"].any()


@prueba
def semana_ausente_de_la_tabla():
    mun = pd.DataFrame({"cod_mpio": ["1", "2"], "zona": ["baja", "media"]})
    z = serie([(100, 400, 600)]).drop(columns="alta").reset_index().melt("semana_inicia", var_name="zona", value_name="casos_210")
    z = z.merge(mun, on="zona").drop(columns="zona").assign(casos_220=0.0)
    entera, sin = b09.por_zona(z, mun), b09.por_zona(z[z["semana_inicia"] != z["semana_inicia"].unique()[104]], mun)
    return elegido(entera)[0]["cumple"].any() and len(sin) == len(entera) and not elegido(sin)[0]["cumple"].any()


@prueba
def pico_de_una_zona_en_el_extremo():
    w = np.arange(400)
    z = serie([(100, 0, 2000)])
    g = np.exp(-((w - 115) / 2.0) ** 2 / 2)
    z["baja"] = np.round(150 * g / g.sum())
    return razon(elegido(z)[0], "el pico de la zona baja")


@prueba
def brote_demasiado_largo():
    t, e = elegido(serie([(200, 4000, 6000, 35.0)]))      # al redondear, la cola deja un escalón que sale como brote pequeño
    return len(e) == 0 and t["razones_para_quedar_fuera"].iloc[0] == "dura más de 104 semanas"


@prueba
def ninguno_valido_para_y_avisa():
    with tempfile.TemporaryDirectory() as d:
        mun = pd.read_csv(RAIZ / "resultados" / "altitud_municipios.csv", dtype={"cod_mpio": str}).drop_duplicates("zona")
        z = serie([(100, 50, 600)]).reset_index().melt("semana_inicia", var_name="zona", value_name="casos_210")
        z.merge(mun[["cod_mpio", "zona"]], on="zona").drop(columns="zona").assign(casos_220=0).to_csv(Path(d) / "e.csv", index=False)
        r = subprocess.run([sys.executable, str(RAIZ / "scripts" / "09_elegir_brote.py"), str(Path(d) / "e.csv"), d], capture_output=True)
        hechos = all((Path(d) / n).exists() for n in ("brotes_candidatos.csv", "casos_zona_semana.csv", "casos_por_zona.png"))
    return r.returncode == 2 and "ningún brote cumple".encode() in r.stdout and hechos


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    filas = []
    for f in PRUEBAS:
        try:
            bien, nota = bool(f()), ""
        except Exception as e:
            bien, nota = False, f"{type(e).__name__}: {e}"
        filas.append({"prueba": f.__name__, "pasa": bien})
        print(f"{'PASA ' if bien else 'FALLA'} {f.__name__.replace('_', ' ')} {nota}")
    t = pd.DataFrame(filas)
    t.to_csv(RAIZ / "resultados" / "simulado" / "10_pruebas.csv", index=False)
    print(f"{t['pasa'].sum()} de {len(t)} pasan")
    sys.exit(0 if t["pasa"].all() else 1)


if __name__ == "__main__":
    main()
