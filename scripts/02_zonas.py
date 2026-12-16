"""Población y temperatura de cada zona de altitud, y tiempo entre contagios que dan las fuentes. Encargo 05, parte A.

Necesita resultados/altitud_municipios.csv (scripts/02_altitud.py) y los dos archivos de población del DANE en
datos/crudos/municipios/ (docs/DATOS.md). Solo imprime conteos y totales por zona.

Uso: python scripts/02_zonas.py
Salida: resultados/zonas_municipios.csv, resultados/poblacion_zona.csv y resultados/zonas_previa_gamma.json
"""
import json
from pathlib import Path

import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
CRUDOS, SALIDA = RAIZ / "datos" / "crudos" / "municipios", RAIZ / "resultados"
ARCHIVOS = [("DCD-area-proypoblacion-Mun-2005-2017_VP.xlsx", "NuevaMpal", 12), ("PPED-AreaMun-2018-2042_VP.xlsx", "PobMunicipalxÁrea", 8)]
ANIOS = range(2005, 2027)
ZONAS = ["baja", "media", "alta"]


def leer(nombre, hoja, fila):
    t = pd.read_excel(CRUDOS / nombre, sheet_name=hoja, header=fila - 1, dtype=str)
    t.columns = [str(c).strip() for c in t.columns]
    t = t.rename(columns={"Población": "poblacion", "TOTAL": "poblacion", "AÑO": "anio", "ÁREA GEOGRÁFICA": "area"})
    # «MPIO» y «DPMP» cambian de papel entre los dos archivos: el código es la columna de números.
    codigo = next(c for c in ("MPIO", "DPMP") if t[c].dropna().str.fullmatch(r"\d{4,5}(\.0)?").mean() > 0.9)
    t["cod_mpio"] = t[codigo].str.replace(r"\.0$", "", regex=True).str.zfill(5)
    t = t[t["cod_mpio"].str.startswith("17", na=False)].copy()
    t["anio"] = pd.to_numeric(t["anio"]).astype(int)
    t["poblacion"] = pd.to_numeric(t["poblacion"])
    areas = sorted(t["area"].str.strip().unique())
    total = t[t["area"].str.strip().str.lower() == "total"]
    partes = t[t["area"].str.strip().str.lower() != "total"].groupby(["cod_mpio", "anio"])["poblacion"].sum()
    dif = (total.set_index(["cod_mpio", "anio"])["poblacion"] - partes).abs().max()
    print(f"{nombre}: {len(t)} filas de Caldas, {t['cod_mpio'].nunique()} municipios, {t['anio'].min()}-{t['anio'].max()}, áreas {areas}, "
          f"diferencia máxima entre el total y sus partes: {dif:g}")
    assert dif <= 1, "el total no es la suma de las áreas"
    return total[["cod_mpio", "anio", "poblacion"]]


# --- tiempo entre contagios según la temperatura, con fuentes de docs/GAMMA.md -------------------------------------------
HUMANA = 5.9                 # incubación en la persona, media (chan2012incubation)
VIDA_RESTANTE = 9.0          # del mosquito a la persona, media (siraj2017temperature)


def eip_chan(T, mortalidad=0.0):
    """Maduración en el mosquito, lognormal de Chan con los coeficientes que reproducen sus medias. Con mortalidad, solo cuentan
    los mosquitos que siguen vivos cuando pueden contagiar."""
    mu, s = np.exp(2.893 - 0.0774 * T), 1 / np.sqrt(4.9)
    x = np.linspace(mu - 8 * s, mu + 8 * s, 20001)
    w = np.exp(-((x - mu) / s) ** 2 / 2 - mortalidad * np.exp(x))
    return float((np.exp(x) * w).sum() / w.sum())


def eip_briere(T):
    return float(1 / (6.65e-5 * T * (T - 10.68) * np.sqrt(45.90 - T))) if T > 10.68 else float("nan")


def tiempos(T):
    return {"siraj, sin descontar mosquitos muertos": HUMANA + eip_chan(T) + VIDA_RESTANTE,
            "siraj, descontándolos": HUMANA + eip_chan(T, 1 / VIDA_RESTANTE) + VIDA_RESTANTE,
            "maduración de huber (Brière) con las etapas de siraj": HUMANA + eip_briere(T) + VIDA_RESTANTE,
            "maduración de huber (Brière) con las etapas de choo": HUMANA + eip_briere(T) + 2,
            "choo, según su código": 16 / 2.7 + 2 + 4.3 * (7.9 - 0.21 * T)}


def main():
    m = pd.read_csv(SALIDA / "altitud_municipios.csv", dtype={"cod_mpio": str})
    p = pd.concat([leer(*a) for a in ARCHIVOS])
    p = p[p["anio"].isin(ANIOS)]
    assert set(p["cod_mpio"]) == set(m["cod_mpio"]), "los códigos no coinciden"
    assert len(p) == 27 * len(ANIOS) and not p.duplicated(["cod_mpio", "anio"]).any() and p["poblacion"].gt(0).all()
    p = p.merge(m[["cod_mpio", "zona", "temperatura_estimada_C"]], on="cod_mpio", validate="many_to_one")
    ancha = p.pivot(index="cod_mpio", columns="anio", values="poblacion").add_prefix("poblacion_")
    m.merge(ancha, on="cod_mpio", validate="one_to_one").to_csv(SALIDA / "zonas_municipios.csv", index=False, encoding="utf-8")
    z = p.groupby(["anio", "zona"])["poblacion"].sum().unstack()[ZONAS]
    z.to_csv(SALIDA / "poblacion_zona.csv", encoding="utf-8")

    p["peso"] = p["poblacion"] * p["temperatura_estimada_C"]
    g = p.groupby(["zona", "anio"])[["peso", "poblacion"]].sum()
    temp = (g["peso"] / g["poblacion"]).unstack()
    meta = {}
    for nombre in ZONAS:
        T = float(temp.loc[nombre].mean())
        extremos = m.loc[m["zona"] == nombre, "temperatura_estimada_C"]
        meta[nombre] = {"temperatura_C_pesada_por_poblacion": round(T, 1), "cambio_entre_anios_C": round(float(np.ptp(temp.loc[nombre])), 2),
                        "cabecera_mas_fria_y_mas_calida_C": [float(extremos.min()), float(extremos.max())],
                        "poblacion_2015": int(z.loc[2015, nombre]), "poblacion_2025": int(z.loc[2025, nombre]),
                        "dias_entre_contagios_segun_fuente": {k: round(v, 1) for k, v in tiempos(T).items()}}
    ref = {str(T): {k: round(v, 1) for k, v in tiempos(T).items()} for T in (16, 18, 20, 22, 24, 25, 26, 28, 30)}
    salida = {"anios": [ANIOS[0], ANIOS[-1]], "zonas": meta, "referencia_por_temperatura_dias": ref,
              "nota": "Por debajo de 22 °C los tiempos son extrapolaciones: no hay medias publicadas."}
    (SALIDA / "zonas_previa_gamma.json").write_text(json.dumps(salida, indent=2, ensure_ascii=False), encoding="utf-8")
    print(z.loc[[2005, 2010, 2015, 2019, 2025]].to_string())
    print(json.dumps(meta, indent=1, ensure_ascii=False))
    print(pd.DataFrame(ref).T.to_string())


if __name__ == "__main__":
    main()
