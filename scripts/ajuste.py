"""Ajuste por máxima verosimilitud de los cinco parámetros de docs/MODELO.md.

Se minimiza D = -2 log L. Los parámetros se buscan en una caja de 0 a 1 que corresponde a los
límites del encargo 03: en logaritmo para Re(0), días, rho e I(0); para k, en log(1 + k/0,01),
que admite k = 0.
"""
from functools import lru_cache

import numpy as np
from scipy.optimize import minimize
from scipy.stats import chi2

from sir import contagios_semanales_rapido, log_verosimilitud

NOMBRES = ["Re0", "dias", "rho", "k", "I0"]
LIMITES = {"Re0": (0.5, 10.0), "dias": (2.0, 21.0), "rho": (1e-4, 1.0), "k": (0.0, 5.0), "I0": (1.0, 1000.0)}
PASOS_POR_SEMANA = 16            # escogido por JuanEs en la parada 1
K0 = 0.01
X_MINIMO = 1e-12                 # evita log(0) si el modelo da una semana sin contagios
UMBRAL = float(chi2.ppf(0.95, 1))   # 3,84, sobre -2 log L (raue2009profile, ecuación 8)
_INF = np.array([np.log(LIMITES[n][0]) if n != "k" else 0.0 for n in NOMBRES])
_SUP = np.array([np.log(LIMITES[n][1]) if n != "k" else np.log1p(LIMITES["k"][1] / K0) for n in NOMBRES])


def a_caja(p):
    """De valores reales (en el orden de NOMBRES) a la caja de 0 a 1."""
    z = np.array([np.log1p(v / K0) if n == "k" else np.log(v) for n, v in zip(NOMBRES, p)])
    return (z - _INF) / (_SUP - _INF)


def de_caja(u):
    z = _INF + np.asarray(u) * (_SUP - _INF)
    return np.array([K0 * np.expm1(v) if n == "k" else np.exp(v) for n, v in zip(NOMBRES, z)])


@lru_cache(maxsize=16)
def _curva(beta, gamma, I0, N, semanas, pasos):
    """La curva no depende de rho ni de k: se guarda para no integrarla otra vez cuando solo cambian esos dos."""
    return contagios_semanales_rapido(beta, gamma, I0, N, semanas, pasos)


def desviacion(p, casos, N, pasos=PASOS_POR_SEMANA):
    """D = -2 log L en valores reales."""
    re0, dias, rho, k, I0 = (float(v) for v in p)
    gamma = 7 / dias
    x = _curva(re0 * gamma, gamma, I0, N, len(casos), pasos)
    return float(-2 * log_verosimilitud(casos, rho * np.maximum(x, X_MINIMO), k))


def ajustar(u0, casos, N, metodo, fijos=None):
    """Minimiza D desde u0. `fijos`: {índice: valor en la caja}. Devuelve (u, D, evaluaciones, converge)."""
    fijos = fijos or {}
    libres = [i for i in range(5) if i not in fijos]
    u = np.array(u0, dtype=float)
    for i, v in fijos.items():
        u[i] = v
    cuenta = [0]

    def f(v):
        cuenta[0] += 1
        w = u.copy()
        w[libres] = v
        return desviacion(de_caja(w), casos, N)

    def gradiente(v, h=1e-5):
        """Diferencias centradas; junto a un borde, hacia adentro."""
        g = np.empty(len(v))
        for i in range(len(v)):
            a, b = v.copy(), v.copy()
            a[i], b[i] = max(v[i] - h, 0.0), min(v[i] + h, 1.0)
            g[i] = (f(b) - f(a)) / (b[i] - a[i])
        return g

    caja = [(0.0, 1.0)] * len(libres)
    if metodo == "L-BFGS-B":
        r = minimize(f, u[libres], jac=gradiente, method=metodo, bounds=caja,
                     options={"maxiter": 500, "ftol": 1e-11, "gtol": 1e-4})
    elif metodo == "Nelder-Mead":
        r = minimize(f, u[libres], method=metodo, bounds=caja,
                     options={"maxiter": 4000, "maxfev": 4000, "xatol": 1e-6, "fatol": 1e-6, "adaptive": True})
    else:
        raise ValueError(metodo)
    u[libres] = r.x
    return u, float(r.fun), cuenta[0], bool(r.success)


def perfil(i, u_mejor, d_mejor, casos, N, fijos=None, d_max=8.0):
    """Perfil del parámetro i: se aleja del óptimo en las dos direcciones y reajusta los demás.

    En cada punto arranca desde el anterior y desde el óptimo, y se queda con el mejor.
    """
    puntos = [(u_mejor[i], d_mejor, u_mejor.copy())]
    for signo in (-1, 1):
        paso, v, anterior, d_anterior = 0.004, u_mejor[i], u_mejor.copy(), d_mejor
        while True:
            nuevo = float(np.clip(v + signo * paso, 0, 1))
            pruebas = [ajustar(a, casos, N, "L-BFGS-B", {**(fijos or {}), i: nuevo}) for a in (anterior, u_mejor)]
            u, d, _, _ = min(pruebas, key=lambda r: r[1])
            if d - d_anterior > 1.2 and paso > 2e-4:   # salto muy grande: se repite con la mitad del paso
                paso /= 2
                continue
            v = nuevo
            puntos.append((v, d, u))
            if d - d_mejor > d_max or v in (0.0, 1.0):
                break
            if d - d_anterior < 0.4:
                paso *= 1.4
            anterior, d_anterior = u, d
    return sorted(puntos, key=lambda p: p[0])


def intervalo(i, puntos, d_mejor):
    """Cortes del perfil con el umbral, por interpolación lineal; None si llega al borde sin cortar."""
    v = np.array([p[0] for p in puntos])
    e = np.array([p[1] for p in puntos]) - d_mejor - UMBRAL
    centro = int(np.argmin(e))
    res = []
    for rango in (range(centro, 0, -1), range(centro, len(v) - 1)):
        corte = None
        for j in rango:
            s = j - 1 if rango.step == -1 else j + 1
            if e[s] > 0:
                corte = v[j] + (v[s] - v[j]) * (0 - e[j]) / (e[s] - e[j])
                break
        if corte is not None:
            u = np.full(5, 0.5)
            u[i] = corte
            corte = float(de_caja(u)[i])
        res.append(corte)
    return res
