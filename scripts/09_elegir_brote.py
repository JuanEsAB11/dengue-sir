"""Elige el brote con la sección 2 de docs/REGLA_DE_DECISION.md. No ajusta ningún modelo. Encargo 05, parte B.

Uso: python scripts/09_elegir_brote.py
Entrada: datos/procesados/casos_municipio_semana.csv y resultados/altitud_municipios.csv
Salida: resultados/casos_zona_semana.csv, resultados/brotes_candidatos.csv y resultados/casos_por_zona.png
Termina con código 2 si ningún brote cumple la regla.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parents[1]
# Números de la regla. No se cambian después de ver los casos.
VENTANA, FRACCION, MARGEN, MINIMO, DURACION = 5, 0.20, 4, 100, 104
PANDEMIA = (pd.Timestamp("2020-03-01"), pd.Timestamp("2021-12-31"))
ZONAS = ["baja", "media"]


def por_zona(casos, municipios):
    """Casos de 210 y 220 sumados, por semana y zona. Una semana sin dato en algún municipio queda vacía."""
    t = casos.merge(municipios[["cod_mpio", "zona"]], on="cod_mpio", validate="many_to_one")
    t["casos"] = t["casos_210"] + t["casos_220"]
    z = t.groupby(["semana_inicia", "zona"])["casos"].agg(lambda s: s.sum() if s.notna().all() else np.nan).unstack()
    z.index = pd.to_datetime(z.index)
    z = z.reindex(pd.date_range(z.index.min(), z.index.max(), freq="7D"))      # una semana ausente también es una semana sin dato
    z.index.name = "semana_inicia"
    return z.astype(float)


def suavizar(s):
    return s.rolling(VENTANA, center=True, min_periods=VENTANA).mean()


def extremos(suave, pico, fraccion=FRACCION, ocupadas=None):
    """Primera semana por debajo de la fracción del pico, hacia atrás y hacia adelante. None si la serie se corta antes."""
    limite, salida = fraccion * suave[pico], []
    for paso in (-1, 1):
        i = pico + paso
        while 0 <= i < len(suave) and not np.isnan(suave[i]) and suave[i] >= limite and not (ocupadas is not None and ocupadas[i]):
            i += paso
        if not 0 <= i < len(suave) or np.isnan(suave[i]):
            salida.append((None, "corte"))
        elif ocupadas is not None and ocupadas[i] and suave[i] >= limite:
            salida.append((None, "solape"))
        else:
            salida.append((i, ""))
    return salida


def buscar(z, fraccion=FRACCION):
    """Todos los brotes, del pico más alto al más bajo, con la razón por la que cada uno queda dentro o fuera."""
    total = z[ZONAS].sum(axis=1, skipna=False)
    suave, suave_zona = suavizar(total).to_numpy(), {q: suavizar(z[q]).to_numpy() for q in ZONAS}
    ocupadas, filas = np.zeros(len(z), dtype=bool), []
    while True:
        libre = np.where(ocupadas | np.isnan(suave), -1.0, suave)
        pico = int(libre.argmax())
        if libre[pico] <= 0:
            break
        if any(0 <= v < len(z) and ocupadas[v] and suave[v] >= suave[pico] for v in (pico - 1, pico + 1)):
            ocupadas[pico] = True      # sigue bajando desde un brote ya anotado: es su cola, no un pico
            continue
        (a, por_a), (b, por_b) = extremos(suave, pico, fraccion, ocupadas)
        razones = []
        if "corte" in (por_a, por_b):
            razones.append("la serie se corta o falta una semana antes de que el brote empiece o termine")
        if "solape" in (por_a, por_b):
            razones.append("es parte de la subida o la bajada de un brote mayor")
        # Se ocupa el tramo del brote, para no volver a contarlo con un pico más bajo.
        i, j = pico, pico
        while i - 1 >= 0 and not ocupadas[i - 1] and suave[i - 1] >= fraccion * suave[pico]:
            i -= 1
        while j + 1 < len(z) and not ocupadas[j + 1] and suave[j + 1] >= fraccion * suave[pico]:
            j += 1
        ocupadas[i:j + 1] = True
        desde, hasta = i if a is None else a, j if b is None else b
        tramo = z.iloc[desde:hasta + 1]
        casos = {q: tramo[q].sum() for q in ZONAS}
        if tramo[ZONAS].isna().any().any():
            razones.append("falta alguna semana")
        if hasta - desde + 1 > DURACION:
            razones.append(f"dura más de {DURACION} semanas")
        for q in ZONAS:
            if casos[q] < MINIMO:
                razones.append(f"la zona {q} tiene menos de {MINIMO} casos")
            s = suave_zona[q][desde:hasta + 1]
            if np.isnan(s).all():
                continue
            p = int(np.nanargmax(s))
            if p < MARGEN or len(s) - 1 - p < MARGEN:
                razones.append(f"el pico de la zona {q} está a menos de {MARGEN} semanas de un extremo")
        inicio, fin = z.index[desde], z.index[hasta]
        if inicio <= PANDEMIA[1] and fin + pd.Timedelta(days=6) >= PANDEMIA[0]:
            razones.append("toca la pandemia")
        filas.append({"inicio": inicio, "pico": z.index[pico], "fin": fin, "semanas": hasta - desde + 1, "casos_baja": casos["baja"],
                      "casos_media": casos["media"], "casos_alta": tramo["alta"].sum() if "alta" in z else np.nan,
                      "cumple": not razones, "razones_para_quedar_fuera": "; ".join(razones)})
    t = pd.DataFrame(filas)
    t["elegido"] = False
    if len(t) and t["cumple"].any():
        c = t[t["cumple"]].assign(menor=lambda x: x[["casos_baja", "casos_media"]].min(axis=1)).sort_values(["menor", "inicio"], ascending=False)
        t.loc[c.index[0], "elegido"] = True
    return t


def figura(z, brotes, ruta):
    zonas = [q for q in ("baja", "media", "alta") if q in z]
    fig, ejes = plt.subplots(len(zonas), 1, figsize=(11, 2.4 * len(zonas) + 0.6), sharex=True)
    for ax, q in zip(np.atleast_1d(ejes), zonas):
        ax.vlines(z.index, 0, z[q], color="#257de0", lw=1.1)
        for _, f in brotes[brotes["elegido"]].iterrows():
            ax.axvspan(f["inicio"], f["fin"] + pd.Timedelta(days=6), color="#f47230", alpha=0.18, lw=0)
        ax.set_title(f"Zona {q}" + (" (no se ajusta)" if q == "alta" else ""), loc="left", fontsize=10, color="#191919")
        ax.set_ylim(bottom=0)
        ax.grid(True, axis="y", color="#e6e6e6", lw=0.6)
        ax.tick_params(colors="#666666", length=0)
        for lado in ax.spines.values():
            lado.set_visible(False)
    fig.suptitle("Casos de dengue por semana de inicio de síntomas" + (" · franja: brote elegido" if brotes["elegido"].any() else " · ningún brote cumple la regla"),
                 x=0.01, ha="left", fontsize=10, color="#191919")
    fig.tight_layout()
    fig.savefig(ruta, dpi=160)
    plt.close(fig)


def main(entrada=RAIZ / "datos" / "procesados" / "casos_municipio_semana.csv", salida=RAIZ / "resultados"):
    casos = pd.read_csv(entrada, dtype={"cod_mpio": str})
    z = por_zona(casos, pd.read_csv(RAIZ / "resultados" / "altitud_municipios.csv", dtype={"cod_mpio": str}))
    brotes = buscar(z)
    z.round().astype("Int64").to_csv(Path(salida) / "casos_zona_semana.csv")
    brotes.to_csv(Path(salida) / "brotes_candidatos.csv", index=False, encoding="utf-8")
    figura(z, brotes, Path(salida) / "casos_por_zona.png")
    pd.set_option("display.width", 250, "display.max_columns", 20, "display.max_colwidth", 90)
    print(f"{len(z)} semanas, {int(z[ZONAS].isna().any(axis=1).sum())} sin dato. Brotes: {len(brotes)}; cumplen: {int(brotes['cumple'].sum())}")
    print(brotes.head(15).to_string(index=False))
    return brotes


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if not main(*sys.argv[1:3])["elegido"].any():
        print("SE DETUVO: ningún brote cumple la regla. No se afloja: decide JuanEs.")
        sys.exit(2)
