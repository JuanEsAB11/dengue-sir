"""Altitud y temperatura estimada de la cabecera de cada municipio de Caldas. Encargo 05, parte A.

Consulta servicios públicos (no hay datos de personas):
- códigos y coordenadas de las cabeceras: DIVIPOLA, DANE (datos.gov.co, gdxc-w37w);
- altitud en esas coordenadas: Copernicus GLO-90 (Open-Meteo); SRTM y ASTER de 30 m (Open Topo Data), para contrastar;
- temperatura media anual 1991-2020 de estaciones del IDEAM (datos.gov.co, nsz2-kzcq).
La temperatura de cada cabecera sale de una recta temperatura-altitud ajustada a las estaciones cercanas: es una estimación.

Uso: python scripts/02_altitud.py      Salida: resultados/altitud_municipios.csv y resultados/temperatura_altitud.json
"""
import json
import time
import urllib.parse
import urllib.request
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

SALIDA = Path(__file__).resolve().parents[1] / "resultados"
DATOS = "https://www.datos.gov.co/resource/"
DEPARTAMENTOS = ("CALDAS", "RISARALDA", "QUINDIO", "QUINDÍO", "TOLIMA", "ANTIOQUIA", "CUNDINAMARCA")
VENTANA = {"latitud": (4.3, 6.2), "longitud": (-76.3, -74.2)}      # alrededor de Caldas
LIMITES, MARGEN = (1000, 2000), 50


def pedir(url):
    r = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(r, timeout=60) as f:
        return json.loads(f.read())


def numero(s):
    return float(str(s).replace(",", "."))


def zona(h):
    return "baja" if h < LIMITES[0] else "media" if h <= LIMITES[1] else "alta"


def main():
    m = pd.DataFrame(pedir(DATOS + "gdxc-w37w.json?$limit=100&cod_dpto=17"))[["cod_mpio", "nom_mpio", "latitud", "longitud"]]
    m[["latitud", "longitud"]] = m[["latitud", "longitud"]].map(numero)
    m = m.sort_values("cod_mpio").reset_index(drop=True)
    assert len(m) == 27 and m["cod_mpio"].is_unique, "se esperaban 27 municipios"
    lat, lon = (",".join(map(str, m[c])) for c in ("latitud", "longitud"))
    m["altitud_m"] = pedir(f"https://api.open-meteo.com/v1/elevation?latitude={lat}&longitude={lon}")["elevation"]
    puntos = "|".join(f"{a},{b}" for a, b in zip(m["latitud"], m["longitud"]))
    for modelo in ("srtm30m", "aster30m"):
        m[f"altitud_{modelo}"] = [r["elevation"] for r in pedir(f"https://api.opentopodata.org/v1/{modelo}?locations={puntos}")["results"]]
        time.sleep(1.5)      # límite del servicio: una consulta por segundo
    alt = m[["altitud_m", "altitud_srtm30m", "altitud_aster30m"]]
    assert alt.notna().all().all(), "falta alguna altitud"
    m["zona"] = m["altitud_m"].map(zona)
    m["tres_modelos_coinciden"] = alt.map(zona).nunique(axis=1) == 1
    m["a_menos_de_50_m_de_un_limite"] = [any(abs(h - x) < MARGEN for h in f for x in LIMITES) for f in alt.to_numpy()]

    filtro = "periodo='1991-2020' and par_metro='TEMPERATURA MEDIA' and upper(departamento) in(" + ",".join(f"'{d}'" for d in DEPARTAMENTOS) + ")"
    e = pd.DataFrame(pedir(DATOS + "nsz2-kzcq.json?$limit=5000&$where=" + urllib.parse.quote(filtro)))
    e = e.dropna(subset=["anual", "altitud_m"])
    for c in ("anual", "altitud_m", "latitud", "longitud"):
        e[c] = e[c].map(numero)
    e = e[e["latitud"].between(*VENTANA["latitud"]) & e["longitud"].between(*VENTANA["longitud"])]
    b, a = np.polyfit(e["altitud_m"], e["anual"], 1)
    resto = e["anual"] - (a + b * e["altitud_m"])
    m["temperatura_estimada_C"] = (a + b * m["altitud_m"]).round(1)
    SALIDA.mkdir(exist_ok=True)
    m.to_csv(SALIDA / "altitud_municipios.csv", index=False, encoding="utf-8")
    meta = {"consultado": str(date.today()), "estaciones": len(e), "estaciones_en_Caldas": int((e["departamento"].str.upper() == "CALDAS").sum()),
            "altitud_estaciones_m": [float(e["altitud_m"].min()), float(e["altitud_m"].max())], "periodo": "1991-2020",
            "T_a_0_m_C": float(a), "cambio_C_por_100_m": float(100 * b), "desviacion_C": float(resto.std(ddof=2)),
            "temperatura_por_zona_sin_pesar_C": m.groupby("zona")["temperatura_estimada_C"].agg(["min", "mean", "max", "count"]).round(1).to_dict("index")}
    (SALIDA / "temperatura_altitud.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print(m.drop(columns=["latitud", "longitud"]).sort_values("altitud_m").to_string(index=False))
    print(json.dumps(meta, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
