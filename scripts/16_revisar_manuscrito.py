"""Coteja las cifras del artículo (manuscrito/latex/, en inglés y en español) con los archivos de resultados/, y revisa citas, figuras y estructura.

Cada comprobación calcula las cifras desde su archivo y busca los mismos números, seguidos y en el mismo orden, en el texto. Calcula también el error del RK4 con los
parámetros del brote real (resultados/error_rk4_2024.json). Sale con código 1 si algo no coincide. No revisa la interpretación, ni las
cifras que vienen de docs/DATOS.md o de otras fuentes.

Uso: python scripts/16_revisar_manuscrito.py
"""
import json
import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp

from sir import contagios_semanales, derivadas, integrar

RAIZ = Path(__file__).resolve().parents[1]
R, S = RAIZ / "resultados", RAIZ / "resultados" / "simulado"


def n(x, d=2):
    return f"{x:.{d}f}".replace(".", ",")


def miles(x):
    return f"{x:,.0f}".replace(",", " ")


def potencia(x):
    m, e = f"{x:.1e}".split("e")
    return f"{m.replace('.', '{,}')}\\times10^{{{int(e)}}}"


def leer(ruta):
    return json.loads(ruta.read_text(encoding="utf-8"))


def error_rk4(a):
    """Mayor error relativo de los contagios semanales, con los parámetros estimados en cada zona."""
    res = {}
    for q, f in a["zonas"].items():
        g, N, I0, w = 7 / f["dias_entre_contagios"], f["poblacion"], f["I0"], a["semanas"]
        s = solve_ivp(lambda t, y: derivadas(y, f["Re0"] * g, g, N), (0, w), [N - I0, I0, 0.0], method="DOP853",
                      rtol=1e-12, atol=1e-9, t_eval=np.arange(w + 1))
        x = -np.diff(s.y[0])
        res[q] = float(np.max(np.abs(contagios_semanales(integrar(f["Re0"] * g, g, I0, N, w, 16)) - x) / x))
    (R / "error_rk4_2024.json").write_text(json.dumps({"error_relativo_maximo_por_semana": res}, indent=2), encoding="utf-8")
    return max(res.values())


def cifras():
    a, c = leer(R / "ajuste_2024.json"), leer(R / "comparacion_2024.json")
    s13, s03, previa = leer(S / "13_resumen.json"), leer(S / "03_resumen.json"), leer(R / "zonas_previa_gamma.json")
    ap = pd.read_csv(R / "apoyo_2024.csv").set_index("variante")
    rv = pd.read_csv(R / "revision_2024.csv").set_index("tramo")
    z = pd.read_csv(R / "casos_zona_semana.csv", index_col=0)
    r0 = pd.read_csv(R / "r0_escenarios_2024.csv").set_index(["zona", "inmunidad_previa_%"])
    muni, b = pd.read_csv(R / "zonas_municipios.csv"), pd.read_csv(R / "brotes_candidatos.csv")
    ti, ol = pd.read_csv(S / "15_tiempos_resumen.csv"), pd.read_csv(S / "15_olas_resumen.csv")
    bo, pares, e3 = (pd.read_csv(S / f) for f in ("13_bondad_resumen.csv", "13_pares.csv", "03_error_rk4.csv"))
    m, l = a["zonas"]["media"], a["zonas"]["baja"]
    brote, lim, cob = z[a["inicio"]:a["fin"]], s13["autocorrelacion_95%_de_una_ola"], s13["cobertura_%"]
    e = {}

    def ic(v, i, d):
        return f"{n(v, d)} ({n(i[0], d)} a {n(i[1], d)})"

    def fila(nombre, *celdas):
        e[nombre] = " | ".join(celdas)
    fila("tabla 2, Re", ic(m["Re0"], m["Re0_95"], 2), ic(l["Re0"], l["Re0_95"], 2))
    fila("tabla 2, r", ic(m["r_por_semana"], m["r_95"], 3), ic(l["r_por_semana"], l["r_95"], 3))
    fila("tabla 2, T", n(m["dias_entre_contagios"], 1), n(l["dias_entre_contagios"], 1))
    fila("tabla 2, rho", n(m["fraccion_efectiva_rho"], 4), n(l["fraccion_efectiva_rho"], 4))
    fila("tabla 2, k", n(m["k"], 3), n(l["k"], 3))
    fila("tabla 2, arranques", str(m["arranques_que_coinciden"]), str(l["arranques_que_coinciden"]))
    fila("tabla 2, dentro", *(n(100 * f["semanas_dentro_del_rango"], 1) + " %" for f in (m, l)))
    fila("tabla 2, autocorrelación", *(f"{n(a['zonas'][q]['autocorrelacion_de_residuos'], 3)} ({n(lim[q], 3)})" for q in ("media", "baja")))
    for q in ("baja", "media", "alta"):
        t = muni[muni["zona"] == q]
        fila(f"tabla 1, {q}", str(len(t)), miles(t["poblacion_2024"].sum()), n(previa["zonas"][q]["temperatura_C_pesada_por_poblacion"], 1) + " °C",
             f"{brote[q].sum():.0f} |")
    for v, f in ap.iterrows():
        con_r = [] if np.isnan(f["sube_Q_r"]) else [n(f["r_media"], 3), n(f["r_baja"], 3), n(f["sube_Q_r"])]
        fila(f"tabla 3, {v}", n(f["Re_media"]), n(f["Re_baja"]), n(f["sube_Q_Re"]), *con_r)
    for p in (30, 50):
        for q in ("media", "baja"):
            f = r0.loc[(q, p)]
            e[f"R0 {q}, {p} %"] = ic(f["R0"], (f["R0_bajo"], f["R0_alto"]), 2)

    u1, u4, p1 = rv.loc["sin las últimas 1"], rv.loc["sin las últimas 4"], rv.loc["sin la primera semana"]
    e["comparación"] = f"sube $Q$ en {n(c['sube_Q_Re'])} (límite 3,84), e igualar $r$, en {n(c['sube_Q_velocidad'])}"
    e["sin la última"] = f"de {n(c['sube_Q_velocidad'])} a {n(u1['sube_Q_r'])}"
    e["sin las cuatro últimas"] = f"queda en {n(u4['sube_Q_r'])}, y el de $R_e(0)$, en {n(u4['sube_Q_Re'])}"
    e["sin la primera"] = f"({n(p1['sube_Q_r'])} y {n(p1['sube_Q_Re'])})"
    e["casos del final"] = "tuvo {:.0f}, {:.0f}, {:.0f} y {:.0f} casos".format(*brote["baja"].iloc[-4:])
    e["Poisson dentro"] = f"solo el {100 * ap.loc['Poisson', 'dentro_media']:.0f} % de las semanas"
    e["total de casos"] = f"{miles(z.sum().sum())} en total"
    e["casos desde 2007"] = f"({z['baja'].sum():.0f} casos desde 2007, frente a {z['media'].sum():.0f}"
    e["altitudes"] = f"entre {muni['altitud_m'].min():.0f} y {muni['altitud_m'].max():.0f} m"
    e["brotes"] = f"De {len(b)} brotes, {int(b['cumple'].sum())} cumplieron"
    otro = b[b["cumple"] & ~b["elegido"]].iloc[0]
    e["el otro brote"] = f"tuvo {otro['casos_baja']:.0f} y {otro['casos_media']:.0f}"
    e["cobertura de Re"] = f"el {n(cob['Re_A'], 1)} % de los casos en la zona media y en el {n(cob['Re_B'], 1)} %"
    e["cobertura de r"] = f"{n(cob['r_A'], 1)} % y {n(cob['r_B'], 1)} %"
    e["menor cobertura"] = f"En {s13['casos_con_cobertura_menor_que_90']} de las {s13['casos']} combinaciones"
    e["diferencias falsas"] = f"a {s13['peor_falsa_r_%']:.0f} % para $r$ y a {s13['peor_falsa_Re_%']:.0f} % para $R_e(0)$"
    e["pares y su autocorrelación"] = "{} pares simulados de una ola ({} y {})".format(
        s13["pares_aceptados"], *(n(pares[f"autocorrelacion_{x}"].max(), 3) for x in "AB"))
    pend = [v["pendiente"] for v in s03["pendientes"].values()]
    e["pendientes del RK4"] = f"{n(min(pend))} a {n(max(pend))}"
    e["error del RK4"] = potencia(e3[e3["pasos_por_semana"] == 16]["error_relativo_max_medibles"].max())
    e["error del RK4 en 2024"] = f"fue de ${potencia(error_rk4(a))}$"
    lejos = ti[ti["dias_baja"] != 17.3]["cobertura_Re_B_%"]
    e["cobertura, lejos del centro"] = f"entre el {lejos.min():.0f} y el {lejos.max():.0f} %"
    e["peor diferencia falsa"] = f"llegan al {ti['declara_diferencia_Re_%'].max():.0f} %"
    cr = ti[["cobertura_r_A_%", "cobertura_r_B_%"]].to_numpy()
    e["cobertura de r, exploratoria"] = f"entre {np.floor(cr.min()):.0f} y {np.ceil(cr.max()):.0f} %"
    e["olas"] = "en el {:.0f} % de los pares; con dos olas en cada zona, en el {:.0f} %".format(*(100 * ol["declara_r"]))
    for q, f, frase in (("media", m, "contagios en la zona media"), ("baja", l, "en la baja")):
        x = f["casos"] / f["fraccion_efectiva_rho"]
        e[f"contagios, {q}"] = f"{x / 1000:.0f} 000 {frase} ({100 * x / f['poblacion']:.0f} %"
    e["dos olas aceptadas"] = f"aceptó el {100 * bo[bo['semanas_entre_picos'] > 0]['acepta'].min():.0f} % de los brotes simulados de dos olas"
    ab = leer(R / "datos_abiertos_comparacion.json")["brote_elegido"]
    assert ab["semanas"] == ab["semanas_iguales_en_las_tres_zonas"], "los datos abiertos difieren de los nuestros en el brote"
    e["datos abiertos"] = f"en las {ab['semanas']} semanas, los mismos conteos ({sum(ab['casos_abiertos'].values())} casos"
    for sep in (18, 10):
        v = 100 * bo[bo["semanas_entre_picos"] == sep]["autocorrelacion_alta"]
        e[f"autocorrelación alta, {sep} semanas"] = f"entre el {v.min():.0f} y el {v.max():.0f} %"
    return e


def numeros(t):
    """Los números de un texto, en orden, sin importar el idioma: 1,58 y 1.58 son iguales, y 101\\,870 es 101870."""
    t = re.sub(r"(?m)(?<!\\)%.*$", "", t)
    for a, b in ((r"R_e\(0\)|R_0|\\Rei|\\Rz", " "), (r"\{([,.])\}", r"\1"), (r"(\d)(?:\\,| )(\d{3})(?!\d)", r"\1\2"), (r"\bseven\b", "7"), (r"\btwo met\b", "2 met"),
                 (r"(\d),(\d)", r"\1.\2")):
        t = re.sub(a, b, t)
    return [float(x) for x in re.findall(r"-?\d+(?:\.\d+)?", t)]


def estructura(t, carpeta):
    """Errores que impedirían compilar o dejarían «??» en el texto. No reemplaza a compilarlo."""
    s = re.sub(r"(?m)(?<!\\)%.*$", "", t)
    mal, pila = [], []
    if len(re.findall(r"(?<!\\)\{", s)) != len(re.findall(r"(?<!\\)\}", s)):
        mal.append("llaves sin cerrar")
    if len(re.findall(r"(?<!\\)\$", s)) % 2:
        mal.append("un $ sin pareja")
    for tipo, n_ in re.findall(r"\\(begin|end)\{([a-z*]+)\}", s):
        if tipo == "begin":
            pila.append(n_)
        elif not pila or pila.pop() != n_:
            mal.append(f"entorno {n_} mal cerrado")
    etiquetas = re.findall(r"\\label\{([^}]+)\}", s)
    mal += [f"entorno {x} sin cerrar" for x in pila] + [f"referencia a {x}, que no existe" for x in set(re.findall(r"\\ref\{([^}]+)\}", s)) - set(etiquetas)]
    mal += [f"etiqueta repetida: {x}" for x in set(etiquetas) if etiquetas.count(x) > 1]
    mal += [f"falta la figura {x}" for x in re.findall(r"\\includegraphics\[[^]]*\]\{([^}]+)\}", s) if not (carpeta / "figuras" / x).exists()]
    mal += [f"hay un carácter raro: {c!r}" for c in set(s) if ord(c) > 127 and c not in "áéíóúüñÁÉÍÓÚÑ¿¡«»°"]
    return mal


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    carpeta, e, falla = RAIZ / "manuscrito" / "latex", cifras(), False
    bib = (carpeta / "referencias.bib").read_text(encoding="utf-8")
    for archivo in ("article_en.tex", "article_es.tex"):
        t = (carpeta / archivo).read_text(encoding="utf-8")
        lista = numeros(t)
        mal = {}
        for k, v in e.items():
            b = numeros(v)
            if not any(lista[i:i + len(b)] == b for i in range(len(lista))):
                mal[k] = v
        claves = {x.strip() for m in re.findall(r"\\cite[pt]\{([^}]+)\}", t) for x in m.split(",")}
        problemas = estructura(t, carpeta) + [f"no está en referencias.bib: {k}" for k in claves if f"{{{k}," not in bib]
        for r in re.findall(r"\\begin\{resumen\}\{(\w+)\}.*?\n(.*?)\\end\{resumen\}", t, re.S):
            palabras = len(r[1].replace("~", " ").split())
            print(f"  {archivo}, {r[0]}: {palabras} palabras (la revista admite 200)")
            problemas += ["resumen de más de 200 palabras"] * (palabras > 200)
        print(f"{archivo}: {len(e) - len(mal)} de {len(e)} cifras coinciden; {len(claves)} fuentes citadas; problemas: {problemas or 'ninguno'}")
        for k, v in mal.items():
            print(f"  NO ESTÁ EN EL TEXTO  {k}: {v}")
        falla |= bool(mal or problemas)
    sys.exit(falla)


if __name__ == "__main__":
    main()
