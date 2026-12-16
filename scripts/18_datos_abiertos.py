"""Compara los casos por zona y semana con los que el INS publica como datos abiertos, ya contados por municipio y semana.

Fuentes, en datos.gov.co: 4hyg-wa9d (2007 a 2022, CC BY-SA 4.0) y wns8-p38i (2022 a 2024, CC BY 4.0). No traen registros de personas.
Los años que están en las dos fuentes se cuentan una sola vez, y el programa se detiene si en ellos las fuentes no coinciden.
Solo compara: los resultados del artículo salen de casos_zona_semana.csv, que no se toca.

Uso: python scripts/18_datos_abiertos.py          (necesita internet)
Salida: resultados/datos_abiertos_zona_semana.csv y resultados/datos_abiertos_comparacion.json
"""
import json
import urllib.parse
import urllib.request
from pathlib import Path

import pandas as pd

R = Path(__file__).resolve().parents[1] / "resultados"
FUENTES, ZONAS, LIMITE = ("4hyg-wa9d", "wns8-p38i"), ["baja", "media", "alta"], 50_000
CLAVE = ["ano", "semana", "cod_mun_o", "cod_eve"]


def pedir(fuente):
    q = {"$select": ",".join(CLAVE) + ",sum(conteo) as casos", "$group": ",".join(CLAVE), "$limit": LIMITE,
         "$where": "upper(departamento_ocurrencia)='CALDAS' and cod_eve in('210','220')"}
    with urllib.request.urlopen(f"https://www.datos.gov.co/resource/{fuente}.json?{urllib.parse.urlencode(q)}", timeout=90) as r:
        d = pd.DataFrame(json.load(r))
    if d.empty or len(d) >= LIMITE:
        raise SystemExit(f"{fuente}: llegaron {len(d)} filas; se esperaban más de 0 y menos de {LIMITE}")
    d = d.apply(pd.to_numeric).astype(int)      # se detiene si algo no es un número
    return d.groupby(CLAVE)["casos"].sum()


def domingo(ano, semana):
    """Domingo en que empieza la semana epidemiológica. La semana 1 es la que contiene el 4 de enero."""
    enero = pd.Timestamp(int(ano), 1, 4)
    return enero - pd.Timedelta(days=(enero.weekday() + 1) % 7) + pd.Timedelta(weeks=int(semana) - 1)


def juntar(a, b):
    comunes = sorted(set(a.index.get_level_values(0)) & set(b.index.get_level_values(0)))
    for ano in comunes:
        if not a.loc[ano].sort_index().equals(b.loc[ano].sort_index()):
            raise SystemExit(f"Las dos fuentes no coinciden en {ano}")
    return pd.concat([a[~a.index.get_level_values(0).isin(comunes)], b]).reset_index(), comunes


def principal():
    d, comunes = juntar(*(pedir(f) for f in FUENTES))
    zona = pd.read_csv(R / "zonas_municipios.csv").set_index("cod_mpio")["zona"]
    d["zona"] = d["cod_mun_o"].map(zona)
    sin_zona = int(d.loc[d["zona"].isna(), "casos"].sum())
    d["semana_inicia"] = [domingo(a, s) for a, s in zip(d["ano"], d["semana"])]
    abiertos = d.dropna(subset=["zona"]).pivot_table(index="semana_inicia", columns="zona", values="casos", aggfunc="sum", fill_value=0)[ZONAS]
    nuestros = pd.read_csv(R / "casos_zona_semana.csv", index_col=0, parse_dates=True)[ZONAS]
    nuestros = nuestros.loc[:abiertos.index.max()]
    abiertos = abiertos.reindex(nuestros.index.union(abiertos.index), fill_value=0).astype(int)
    nuestros = nuestros.reindex(abiertos.index, fill_value=0)
    brotes = pd.read_csv(R / "brotes_candidatos.csv")
    b = brotes[brotes["elegido"].astype(bool)].iloc[0]

    def comparar(desde, hasta):
        x, y = nuestros.loc[desde:hasta], abiertos.loc[desde:hasta]
        return {"semanas": len(x), "semanas_iguales_en_las_tres_zonas": int((x == y).all(axis=1).sum()), "mayor_diferencia_en_una_semana": int((x - y).abs().max().max()),
                "casos_nuestros": x.sum().astype(int).to_dict(), "casos_abiertos": y.sum().astype(int).to_dict()}
    iguales = (nuestros == abiertos).all(axis=1)
    res = {"fuentes": [f"https://www.datos.gov.co/d/{f}" for f in FUENTES], "consulta": pd.Timestamp.now().strftime("%Y-%m-%d"),
           "anos_en_las_dos_fuentes": [int(a) for a in comunes], "casos_abiertos_sin_municipio": sin_zona,
           "brote_elegido": comparar(b["inicio"], b["fin"]), "toda_la_serie": comparar(abiertos.index.min(), abiertos.index.max()),
           "anos_con_semanas_distintas": {str(a): int(c) for a, c in (~iguales).groupby((iguales.index + pd.Timedelta(days=3)).year).sum().items() if c}}
    abiertos.to_csv(R / "datos_abiertos_zona_semana.csv", lineterminator="\n")
    (R / "datos_abiertos_comparacion.json").write_text(json.dumps(res, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(res, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    principal()
