"""Cuenta casos de dengue por municipio de Caldas y semana epidemiológica. Encargo 05, parte B.

Lee los archivos del Portal SIVIGILA (.xlsx o .csv) que JuanEs deja en datos/crudos/sivigila/. Son registros individuales de salud, por
eso este programa:
- revisa primero los nombres de las columnas y se detiene si alguna parece identificar a una persona, salvo las de AUTORIZADAS, que no usa;
- lee fila por fila, cuenta solo con las columnas de COLUMNAS y no guarda ningún registro. Para saber si una fila está repetida calcula
  una huella (sha256) con las demás columnas, salvo las personales; la huella vive en la memoria y no se escribe;
- solo imprime nombres de columnas y conteos, y sus errores no muestran el contenido de las filas.

Uso: python scripts/01_agregar.py [carpeta_de_entrada archivo_de_salida]
Salida: datos/procesados/casos_municipio_semana.csv (fuera de git)
"""
import contextlib
import csv
import hashlib
import re
import sys
import unicodedata
from collections import Counter
from datetime import date, datetime, timedelta
from pathlib import Path

import openpyxl
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
ENTRADA, SALIDA = RAIZ / "datos" / "crudos" / "sivigila", RAIZ / "datos" / "procesados" / "casos_municipio_semana.csv"
EVENTOS, DEPARTAMENTO = ("210", "220"), "17"
# Nombre propio -> nombres posibles en el archivo, sin tildes y en minúscula. Son los del archivo de 2020 (docs/DATOS.md); si otro año usa
# otros, el programa se detiene y dice cuáles trae.
COLUMNAS = {"evento": ("cod_eve",), "anio": ("ano",), "semana": ("semana",), "inicio_sintomas": ("ini_sin",), "dpto": ("cod_dpto_o",), "mun": ("cod_mun_o",),
            "tipo": ("tip_cas",), "ajuste": ("ajuste",)}
OPCIONALES = {"ajuste"}
# Qué casos cuentan (aprobado por JuanEs el 2026-12-15). Lo que no esté en TIPOS no se cuenta, y se informa cuántos son.
TIPOS = {"2": "probable", "3": "confirmado por laboratorio", "4": "confirmado por clínica", "5": "confirmado por nexo epidemiológico"}
AJUSTES_FUERA = {"6": "descartado", "D": "error de digitación"}      # los que excluye el INS en su informe de dengue de 2023
PERSONALES = re.compile(r"^(pri|seg)(mer|undo)?_?(nom|ape)|apellid|num_?(ide|doc)|identificacion|^documento|cedula|telefono|celular|"
                        r"direccion|^dir_|correo|e_?mail|^cer_def$|^nombres?$|nombres?_?(y_|del?_)?(paciente|persona|completo|acudiente)|paciente")

# Columnas de PERSONALES que JuanEs acepta que estén en el archivo, sin usarlas (2026-12-15: número del certificado de defunción).
AUTORIZADAS = frozenset({"cer_def"})
# Años en que se usa la columna `semana` y no la fecha de inicio de síntomas, que ahí no es creíble (aprobado por JuanEs el 2026-12-15,
# antes de ver los brotes; resultados/calidad_fechas.csv).
ANIOS_POR_SEMANA = frozenset({"2013"})
TOPES = (65_535, 1_048_575)     # filas de datos que caben en una hoja de Excel antigua y en una actual


class Detener(Exception):
    """Problema que se puede contar sin mostrar ninguna fila."""


def simple(s):
    s = unicodedata.normalize("NFKD", str(s)).encode("ascii", "ignore").decode().strip().lower()
    return re.sub(r"[^a-z0-9]+", "_", s).strip("_")


def texto(v):
    """Código como texto: 210, 210.0 y «210» son lo mismo."""
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return re.sub(r"\.0$", "", str(v).strip()).upper()


def fecha(v):
    if isinstance(v, datetime):
        return v.date()
    if isinstance(v, date):
        return v
    s = (re.split(r"[\sT]", str(v or "").strip()) or [""])[0]      # sin la hora. El portal escribe «5/06/2019 12:00:00 a. m.»
    for f in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(s, f).date()
        except ValueError:
            pass
    return None


def domingo(d):
    """La semana epidemiológica va de domingo a sábado."""
    return d - timedelta(days=(d.weekday() + 1) % 7)


def semana_epi(dom):
    """Año y número de la semana que empieza ese domingo: es del año que tiene al menos cuatro de sus días."""
    anio = (dom + timedelta(days=3)).year
    return anio, (dom - domingo(date(anio, 1, 4))).days // 7 + 1


def domingo_de_semana(anio, semana):
    """Domingo en que empieza esa semana epidemiológica. None si ese año no la tiene."""
    if not (anio.isdigit() and semana.isdigit()):
        return None
    d = domingo(date(int(anio), 1, 4)) + timedelta(days=7 * (int(semana) - 1))
    return d if semana_epi(d) == (int(anio), int(semana)) else None


def municipio(dpto, mun):
    dpto, mun = texto(dpto), texto(mun)
    if not mun.isdigit() or not dpto.isdigit():
        return None
    return mun.zfill(5) if len(mun) > 3 else dpto.zfill(2) + mun.zfill(3)


def tablas(ruta):
    """Da (nombre de la hoja, encabezado, filas) sin cargar el archivo entero."""
    if ruta.suffix.lower() == ".xlsx":
        libro = openpyxl.load_workbook(ruta, read_only=True, data_only=True)
        try:
            for hoja in libro.worksheets:
                filas = hoja.iter_rows(values_only=True)
                yield hoja.title, list(next(filas, ())), filas
        finally:
            libro.close()
    elif ruta.suffix.lower() == ".csv":
        for codificacion in ("utf-8-sig", "latin-1"):
            try:
                with open(ruta, encoding=codificacion, newline="") as f:
                    for _ in f:
                        pass
                break
            except UnicodeDecodeError:
                continue
        with open(ruta, encoding=codificacion, newline="") as f:
            primera = f.readline()
            f.seek(0)
            filas = csv.reader(f, delimiter=max(",;\t|", key=primera.count))
            yield ruta.stem, next(filas, []), filas
    else:
        raise Detener(f"{ruta.name}: tipo de archivo no previsto ({ruta.suffix})")


def ubicar(nombre, encabezado):
    nombres = [simple(c) if c is not None else "" for c in encabezado]
    malas = [n for n in nombres if PERSONALES.search(n) and n not in AUTORIZADAS]
    if malas:
        raise Detener(f"{nombre}: hay columnas que parecen identificar personas: {', '.join(malas)}. No se leyó ninguna fila.")
    lugar = {}
    for propio, posibles in COLUMNAS.items():
        i = [nombres.index(p) for p in posibles if p in nombres]
        if i:
            lugar[propio] = i[0]
        elif propio not in OPCIONALES:
            raise Detener(f"{nombre}: falta la columna de «{propio}» ({' o '.join(posibles)}). Columnas: {', '.join(nombres)}")
    return nombres, lugar


def leer(carpeta):
    rutas = sorted(p for p in Path(carpeta).rglob("*") if p.is_file() and not p.name.startswith(("~$", ".")))
    if not rutas:
        raise Detener(f"no hay archivos en {carpeta}")
    casos, cuenta, cobertura, vistos = Counter(), Counter(), set(), set()
    por_anio, tipos, ajustes, columnas_vistas = Counter(), Counter(), Counter(), set()
    for ruta in rutas:
        utiles, hojas = 0, tablas(ruta)
        with contextlib.closing(hojas):      # el archivo se cierra también si el programa se detiene
            for hoja, encabezado, filas in hojas:
                if not any(c is not None and str(c).strip() for c in encabezado):
                    continue
                nombres, lugar = ubicar(f"{ruta.name}, hoja {hoja}", encabezado)
                if tuple(nombres) not in columnas_vistas:
                    columnas_vistas.add(tuple(nombres))
                    print(f"{ruta.name}: {len(nombres)} columnas: {', '.join(nombres)}")
                sin_consecutivo = [i for i, n in enumerate(nombres) if n != "consecutive" and not PERSONALES.search(n)]
                ultimo, antes = max(lugar.values()), utiles
                for fila in filas:
                    if fila is None or len(fila) <= ultimo or all(v is None or v == "" for v in fila):
                        continue
                    utiles += 1
                    v = {k: fila[i] for k, i in lugar.items()}
                    evento, anio = texto(v["evento"]), texto(v["anio"])
                    if evento not in EVENTOS:
                        cuenta["de otro evento"] += 1
                        continue
                    cobertura.add((evento, anio))
                    dpto, mun = texto(v["dpto"]), municipio(v["dpto"], v["mun"])
                    if dpto.zfill(2) != DEPARTAMENTO:
                        cuenta["sin departamento" if not dpto else "de otro departamento"] += 1
                        continue
                    cuenta["de Caldas"] += 1
                    huella = hashlib.sha256("|".join(texto(fila[i]) if i < len(fila) else "" for i in sin_consecutivo).encode()).digest()
                    cuenta["de Caldas, repetidas (no se quitan)"] += huella in vistos
                    vistos.add(huella)
                    tipo, ajuste = texto(v["tipo"]), texto(v.get("ajuste"))
                    tipos[tipo or "vacío"] += 1
                    ajustes[ajuste or "vacío"] += 1
                    if ajuste in AJUSTES_FUERA or tipo not in TIPOS:
                        cuenta["de Caldas, fuera por tipo o ajuste"] += 1
                        continue
                    d = domingo_de_semana(anio, texto(v["semana"])) if anio in ANIOS_POR_SEMANA else fecha(v["inicio_sintomas"])
                    if mun is None or not mun.startswith(DEPARTAMENTO) or mun.endswith("000"):
                        cuenta["de Caldas, fuera por no tener municipio"] += 1
                        continue
                    if d is None or not 2000 <= d.year <= date.today().year:
                        cuenta["de Caldas, fuera por no tener fecha o semana"] += 1
                        continue
                    casos[mun, domingo(d), evento] += 1
                    cuenta["de Caldas, contadas"] += 1
                    cuenta["de Caldas, contadas por la columna semana"] += anio in ANIOS_POR_SEMANA
                    por_anio[semana_epi(domingo(d))[0], evento] += 1
                if utiles - antes in TOPES:
                    print(f"AVISO: {ruta.name}, hoja {hoja}, llega justo al tope de filas de Excel. Puede estar cortado.")
        print(f"{ruta.name}: {utiles} filas")
        cuenta["leídas"] += utiles
    return casos, cuenta, cobertura, por_anio, tipos, ajustes


def tabla(casos, cobertura, codigos):
    """Todas las semanas de los años cubiertos. Cero si están los archivos de 210 y 220 de ese año; vacío si falta alguno."""
    fuera = {m for m, _, _ in casos} - set(codigos)
    if fuera:
        raise Detener(f"hay {len(fuera)} códigos de municipio que no están en resultados/altitud_municipios.csv")
    anios = {int(a) for _, a in cobertura if a.isdigit()}
    completos = {a for a in anios if all((e, str(a)) in cobertura for e in EVENTOS)}
    dom, filas = domingo(date(min(anios), 1, 4)), []
    while semana_epi(dom)[0] <= max(anios):
        a, s = semana_epi(dom)
        for m in codigos:
            n = [casos.get((m, dom, e), 0) if a in completos else None for e in EVENTOS]
            filas.append((m, dom.isoformat(), a, s, *n))
        dom += timedelta(days=7)
    t = pd.DataFrame(filas, columns=["cod_mpio", "semana_inicia", "anio_epi", "semana_epi", "casos_210", "casos_220"])
    return t.astype({"casos_210": "Int64", "casos_220": "Int64"}), completos, anios


def main(entrada=ENTRADA, salida=SALIDA):
    codigos = sorted(pd.read_csv(RAIZ / "resultados" / "altitud_municipios.csv", dtype={"cod_mpio": str})["cod_mpio"])
    casos, cuenta, cobertura, por_anio, tipos, ajustes = leer(entrada)
    if not cobertura:
        raise Detener("ningún archivo tiene casos de 210 o 220")
    t, completos, anios = tabla(casos, cobertura, codigos)
    print("\nFilas " + "; ".join(f"{k}: {n}" for k, n in cuenta.items()))
    print("Tipo de caso en Caldas:", dict(sorted(tipos.items())), "| ajuste:", dict(sorted(ajustes.items())))
    print("Casos contados por año epidemiológico (210, 220):", {a: tuple(por_anio[a, e] for e in EVENTOS) for a in sorted({a for a, _ in por_anio})})
    faltan = sorted(set(range(min(anios), max(anios) + 1)) - completos)
    print("Años sin los dos archivos, que quedan vacíos:", faltan or "ninguno")
    dentro = int(t[["casos_210", "casos_220"]].sum().sum())
    print(f"En la tabla: {dentro}. Fuera por caer en un año sin sus dos archivos: {cuenta['de Caldas, contadas'] - dentro}")
    Path(salida).parent.mkdir(parents=True, exist_ok=True)
    t.to_csv(salida, index=False)
    return t, cuenta


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        main(*sys.argv[1:3])
    except Detener as e:
        sys.exit(f"SE DETUVO: {e}")
    except Exception as e:      # el mensaje original podría mostrar el contenido de una fila
        tb = e.__traceback__
        while tb.tb_next:
            tb = tb.tb_next
        sys.exit(f"SE DETUVO: error {type(e).__name__} en la línea {tb.tb_lineno} de {Path(tb.tb_frame.f_code.co_filename).name}")
