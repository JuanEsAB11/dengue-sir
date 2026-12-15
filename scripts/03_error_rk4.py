"""Error del RK4 propio contra solve_ivp, y comprobación de la verosimilitud contra SciPy.

Encargo 03, pasos 1 y 2. Todo es simulado.
Uso: python scripts/03_error_rk4.py     Salida: resultados/simulado/03_*
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp
from scipy.stats import nbinom, poisson

from sir import contagios_semanales, derivadas, integrar, log_verosimilitud

SALIDA = Path(__file__).resolve().parents[1] / "resultados" / "simulado"
N, I0, SEMANAS = 100_000, 10.0, 52
PASOS = [1, 2, 4, 8, 16, 32, 64]          # pasos por semana
TOLERANCIA = 1e-3                          # 0,1 %
X_MEDIBLE = 1e-4   # contagios por semana; por debajo, S(w-1) - S(w) pierde cifras por redondeo
ESCENARIOS = [("Re = 1,2", 1.2, 5.0), ("Re = 1,5", 1.5, 5.0), ("Re = 2,0", 2.0, 5.0)]  # nombre, Re(0), días
# Mapa dentro de los límites de búsqueda del encargo: el optimizador puede pasar por cualquiera.
MAPA_RE = [1.2, 1.5, 2.0, 3.0, 5.0, 10.0]
MAPA_DIAS = [2.0, 3.0, 5.0, 7.0, 14.0, 21.0]
MAPA_PASOS = [4, 8, 16, 32, 64]


def referencia(beta, gamma, rtol=1e-12):
    s = solve_ivp(lambda t, y: derivadas(y, beta, gamma, N), (0, SEMANAS), [N - I0, I0, 0.0],
                  method="DOP853", t_eval=np.arange(SEMANAS + 1), rtol=rtol, atol=1e-10)
    if not s.success:
        raise RuntimeError(s.message)
    return s.y.T


def medir():
    filas = []
    for nombre, re0, dias in ESCENARIOS:
        gamma = 7 / dias
        beta = re0 * gamma
        ref = referencia(beta, gamma)
        x_ref = contagios_semanales(ref)
        duda = np.abs(x_ref - contagios_semanales(referencia(beta, gamma, 1e-11)))
        for n in PASOS:
            with np.errstate(all="ignore"):
                y = integrar(beta, gamma, I0, N, SEMANAS, n)
                x = contagios_semanales(y)
                rel = np.abs(x - x_ref) / x_ref
            con_contagios = x_ref >= 1
            filas.append({
                "escenario": nombre, "Re0": re0, "dias_infeccioso": dias, "pasos_por_semana": n, "h_semanas": 1 / n,
                "error_max_estado_sobre_N": np.abs(y - ref).max() / N,
                "error_relativo_max_medibles": rel[x_ref >= X_MEDIBLE].max(),
                "error_relativo_max_x_ge_1": rel[con_contagios].max(),
                "semanas_medibles": int((x_ref >= X_MEDIBLE).sum()),
                "semanas_con_x_ge_1": int(con_contagios.sum()),
                "duda_relativa_referencia_medibles": (duda / np.maximum(x_ref, X_MEDIBLE)).max(),
                "error_conservacion_sobre_N": np.abs(y.sum(axis=1) - N).max() / N,
            })
    return pd.DataFrame(filas)


def medir_mapa():
    """Mayor error relativo en las semanas con al menos un contagio, dentro de los límites de búsqueda."""
    filas = []
    for re0 in MAPA_RE:
        for dias in MAPA_DIAS:
            gamma = 7 / dias
            x_ref = contagios_semanales(referencia(re0 * gamma, gamma))
            usar = x_ref >= 1
            for n in MAPA_PASOS:
                with np.errstate(all="ignore"):
                    y = integrar(re0 * gamma, gamma, I0, N, SEMANAS, n)
                    e = (np.abs(contagios_semanales(y) - x_ref)[usar] / x_ref[usar]).max()
                filas.append({"Re0": re0, "dias_infeccioso": dias, "pasos_por_semana": n,
                              "estable": bool(np.isfinite(y).all() and y.min() > -1e-6 * N), "error_relativo_max_x_ge_1": e})
    return pd.DataFrame(filas)


def pendientes(tabla):
    """Pendiente por mínimos cuadrados en log-log, con pasos de 1/4 a 1/64, y la local de cada par."""
    res = {}
    for nombre, g in tabla.groupby("escenario", sort=False):
        e = g["error_max_estado_sobre_N"].to_numpy()
        h = g["h_semanas"].to_numpy()
        usar = h <= 0.25
        res[nombre] = {"pendiente": float(np.polyfit(np.log(h[usar]), np.log(e[usar]), 1)[0]),
                       "locales": [float(v) for v in np.log2(e[:-1] / e[1:])]}
    return res


def comprobar_verosimilitud():
    casos = np.arange(0, 301)
    res = {}
    for k in (0.05, 0.2, 1.0, 5.0):
        peor = 0.0
        for mu in (0.01, 0.5, 5.0, 50.0, 200.0):
            propia = np.array([log_verosimilitud([c], np.array([mu]), k) for c in casos])
            peor = max(peor, np.abs(propia / nbinom.logpmf(casos, 1 / k, 1 / (1 + k * mu)) - 1).max())
        res[f"k={k}: diferencia relativa maxima con nbinom"] = float(peor)
    for k in (0.0, 1e-12, 1e-8):
        peor = 0.0
        for mu in (0.01, 0.5, 5.0, 50.0, 200.0):
            propia = np.array([log_verosimilitud([c], np.array([mu]), k) for c in casos])
            peor = max(peor, np.abs(propia / poisson.logpmf(casos, mu) - 1).max())
        res[f"k={k}: diferencia relativa maxima con poisson"] = float(peor)
    # Media, varianza y suma de probabilidades con k = 0,2 y mu = 12
    c = np.arange(0, 3000)
    p = np.exp([log_verosimilitud([v], np.array([12.0]), 0.2) for v in c])
    media = (c * p).sum()
    res["k=0.2, mu=12"] = {"suma": float(p.sum()), "media": float(media),
                           "varianza": float((c**2 * p).sum() - media**2), "varianza_esperada": 12 + 0.2 * 144}
    return res


def figura(tabla, pend):
    tinta, gris = "#191919", "#666666"
    colores = ["#257de0", "#f47230", "#00b894"]
    plt.rcParams.update({"font.family": "sans-serif", "font.size": 10})
    fig, ax = plt.subplots(figsize=(7.6, 4.8))
    for (nombre, g), color, marca in zip(tabla.groupby("escenario", sort=False), colores, "osD"):
        ax.loglog(g["h_semanas"], g["error_max_estado_sobre_N"], color=color, lw=2, marker=marca, ms=7, mec="white", mew=1)
        texto = f"{nombre}\npendiente {pend[nombre]['pendiente']:.2f}".replace(".", ",")
        ax.annotate(texto, (1, g["error_max_estado_sobre_N"].iloc[0]), xytext=(10, 0), textcoords="offset points",
                    va="center", color=tinta, fontsize=9)
    h = np.array([1 / 64, 1 / 4])
    ax.loglog(h, 1.5e-13 * (h * 64) ** 4, color=gris, lw=1.2, ls="--")
    ax.annotate("pendiente 4", (1 / 4, 1.5e-13 * 16**4), xytext=(6, 0), textcoords="offset points", va="center",
                color=gris, fontsize=9)
    ax.set_xticks([1 / n for n in PASOS], ["1" if n == 1 else f"1/{n}" for n in PASOS])
    ax.minorticks_off()
    ax.set_xlim(1 / 80, 3)
    ax.set_xlabel("Tamaño del paso (semanas)", color=tinta)
    ax.set_ylabel("Error máximo, como fracción de N", color=tinta)
    ax.set_title("Error del RK4 propio frente a solve_ivp · simulado", loc="left", color=tinta, fontsize=12)
    ax.grid(True, color="#e6e6e6", lw=0.6)
    ax.tick_params(colors=gris, length=0)
    for lado in ax.spines.values():
        lado.set_visible(False)
    fig.tight_layout()
    fig.savefig(SALIDA / "03_error_rk4.png", dpi=160)
    plt.close(fig)


def main():
    SALIDA.mkdir(parents=True, exist_ok=True)
    tabla = medir()
    mapa = medir_mapa()
    pend = pendientes(tabla)
    elegido = {}
    for nombre, g in tabla.groupby("escenario", sort=False):
        for col in ("error_relativo_max_medibles", "error_relativo_max_x_ge_1"):
            ok = g.loc[g[col] < TOLERANCIA, "pasos_por_semana"]
            elegido.setdefault(nombre, {})[col] = int(ok.min()) if len(ok) else None
    por_paso = {}
    for n, g in mapa.groupby("pasos_por_semana"):
        por_paso[int(n)] = {"combinaciones": len(g), "inestables": int((~g["estable"]).sum()),
                            "cumplen_0.1%": int((g["error_relativo_max_x_ge_1"] < TOLERANCIA).sum())}
    resumen = {"simulado": True, "N": N, "I0": I0, "semanas": SEMANAS, "tolerancia_relativa": TOLERANCIA,
               "pendientes": pend, "pasos_por_semana_minimos": elegido, "mapa_limites_de_busqueda": por_paso,
               "verosimilitud": comprobar_verosimilitud()}
    tabla.to_csv(SALIDA / "03_error_rk4.csv", index=False)
    mapa.to_csv(SALIDA / "03_mapa_paso.csv", index=False)
    (SALIDA / "03_resumen.json").write_text(json.dumps(resumen, indent=2, ensure_ascii=False), encoding="utf-8")
    figura(tabla, pend)
    print(tabla.drop(columns=["Re0", "dias_infeccioso", "h_semanas"]).to_string(index=False, float_format="%.2e"))
    for n in MAPA_PASOS:
        print(f"\nError con {n} pasos por semana (filas: Re; columnas: días)")
        print(mapa[mapa["pasos_por_semana"] == n].pivot(index="Re0", columns="dias_infeccioso",
              values="error_relativo_max_x_ge_1").to_string(float_format="%.1e"))
    print(json.dumps(resumen, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
