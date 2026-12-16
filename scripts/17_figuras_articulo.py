"""Figuras del artículo, en inglés y en español, a partir de resultados/. No calcula nada nuevo.

Uso: python scripts/17_figuras_articulo.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.ticker import MaxNLocator

RAIZ = Path(__file__).resolve().parents[1]
R, SALIDA = RAIZ / "resultados", RAIZ / "manuscrito" / "latex" / "figuras"
COLOR = {"baja": "#f47230", "media": "#257de0", "alta": "#4d4d4d"}
TEXTO = {
    "en": {"baja": "Low zone", "media": "Middle zone", "alta": "High zone (not modeled)", "casos": "Cases per week", "semana": "Week of symptom onset",
           "residuo": "Pearson\nresidual", "rango": "95 % range of the model", "modelo": "Model", "puntos": "Reported cases"},
    "es": {"baja": "Zona baja", "media": "Zona media", "alta": "Zona alta (no se ajusta)", "casos": "Casos por semana", "semana": "Semana de inicio de síntomas",
           "residuo": "Residuo\nde Pearson", "rango": "Rango del 95 % del modelo", "modelo": "Modelo", "puntos": "Casos notificados"}}


def limpiar(ax):
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    for lado in ("left", "bottom"):
        ax.spines[lado].set_color("#808080")
    ax.tick_params(colors="#333333", length=3, labelsize=8)
    ax.grid(True, axis="y", color="#e6e6e6", lw=0.5)
    ax.set_axisbelow(True)


def casos(t, idioma):
    z = pd.read_csv(R / "casos_zona_semana.csv", index_col=0, parse_dates=True)
    b = pd.read_csv(R / "brotes_candidatos.csv", parse_dates=["inicio", "fin"])
    b = b[b["elegido"]].iloc[0]
    fig, ejes = plt.subplots(3, 1, figsize=(6.4, 5.4), sharex=True)
    for ax, q in zip(ejes, ("baja", "media", "alta")):
        ax.axvspan(b["inicio"], b["fin"] + pd.Timedelta(days=6), color="#d9d9d9", lw=0)
        ax.vlines(z.index, 0, z[q], color=COLOR[q], lw=0.8)
        ax.set_title(t[q], loc="left", fontsize=9)
        ax.set_ylim(bottom=0)
        ax.set_xlim(pd.Timestamp("2006-12-01"), pd.Timestamp("2026-01-31"))
        ax.yaxis.set_major_locator(MaxNLocator(4, integer=True))
        limpiar(ax)
    ejes[1].set_ylabel(t["casos"], fontsize=9)
    ejes[2].set_xlabel(t["semana"], fontsize=9)
    fig.tight_layout(h_pad=0.8)
    fig.savefig(SALIDA / f"cases_{idioma}.png", dpi=300)
    plt.close(fig)


def ajuste(t, idioma):
    s = pd.read_csv(R / "ajuste_2024_semanas.csv", parse_dates=["semana_inicia"])
    fig, ejes = plt.subplots(2, 2, figsize=(6.4, 4.5), sharex=True, gridspec_kw={"height_ratios": [2.6, 1.1]})
    for q, (ax, rx) in zip(("media", "baja"), ejes.T):
        f = s[s["zona"] == q]
        x = f["semana_inicia"]
        ax.fill_between(x, f["bajo"], f["alto"], color=COLOR[q], alpha=0.2, lw=0, label=t["rango"])
        ax.plot(x, f["esperados"], color=COLOR[q], lw=1.8, label=t["modelo"])
        ax.plot(x, f["casos"], "o", color="#191919", ms=2.8, label=t["puntos"])
        ax.set_title(t[q], loc="left", fontsize=9)
        ax.set_ylim(0, 1.32 * max(f["alto"].max(), f["casos"].max()))
        ax.legend(frameon=False, fontsize=7, loc="upper right", labelspacing=0.3)
        ax.yaxis.set_major_locator(MaxNLocator(6, integer=True))
        rx.vlines(x, 0, f["residuo"], color=COLOR[q], lw=1.6)
        rx.axhline(0, color="#191919", lw=0.7)
        rx.set_ylim(-3, 3)
        rx.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(3, 5, 7, 9, 11)))
        rx.xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m"))
        rx.set_xlabel(t["semana"], fontsize=8.5)
        for e in (ax, rx):
            limpiar(e)
        rx.tick_params(axis="x", labelsize=7)
    ejes[0, 0].set_ylabel(t["casos"], fontsize=9)
    ejes[1, 0].set_ylabel(t["residuo"], fontsize=9)
    fig.tight_layout()
    fig.savefig(SALIDA / f"fit_{idioma}.png", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    SALIDA.mkdir(parents=True, exist_ok=True)
    for idioma, t in TEXTO.items():
        casos(t, idioma)
        ajuste(t, idioma)
    print("4 figuras en", SALIDA.relative_to(RAIZ).as_posix())
