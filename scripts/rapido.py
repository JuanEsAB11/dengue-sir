"""Q y su gradiente, compilados con numba. Mismas fórmulas de sir.py, ajuste.py y 07; diferencias centradas con el mismo paso."""
import importlib
import numpy as np
from numba import njit
from scipy.optimize import minimize
from scipy.special import gammaln
import ajuste as aj
from sir import contagios_semanales_rapido as curva

z07 = importlib.import_module("07_gamma_por_zona")
INF, SUP = np.array(aj._INF, dtype=float), np.array(aj._SUP, dtype=float)
K0, X_MIN, PASOS, H = float(aj.K0), float(aj.X_MINIMO), int(aj.PASOS_POR_SEMANA), 1e-5


@njit(cache=True)
def _menos2logl(x, casos, lg, rho, k):
    s, cmax = 0.0, 0
    for c in casos:
        cmax = max(cmax, c)
    ac = np.zeros(cmax + 1)
    for j in range(cmax):
        ac[j + 1] = ac[j] + np.log1p(k * j)
    for w in range(len(casos)):
        mu = rho * max(x[w], X_MIN)
        lk = np.log1p(k * mu)
        c = casos[w]
        s += ac[c] + c * (np.log(mu) - lk) - (lk / k if k > 0 else mu) - lg[w]
    return -2 * s


@njit(cache=True)
def _real(u, i):
    z = INF[i] + u * (SUP[i] - INF[i])
    return K0 * np.expm1(z) if i == 3 else np.exp(z)


@njit(cache=True)
def _curva(u, N, n):
    g = 7 / _real(u[1], 1)
    return curva(_real(u[0], 0) * g, g, _real(u[4], 4), N, n, PASOS)


@njit(cache=True)
def q_y_grad(u, casos, lg, N, m, s, lo, hi, fija_re):
    n = len(casos)
    rho, k = _real(u[2], 2), _real(u[3], 3)
    x = _curva(u, N, n)
    q = _menos2logl(x, casos, lg, rho, k) + ((np.log(_real(u[1], 1)) - m) / s) ** 2
    g = np.zeros(5)
    for i in range(5):
        if i == 0 and fija_re:
            continue
        a, b = u.copy(), u.copy()
        a[i], b[i] = max(u[i] - H, lo[i]), min(u[i] + H, hi[i])
        v = np.zeros(2)
        for j, w in enumerate((a, b)):
            xx = x if i in (2, 3) else _curva(w, N, n)
            v[j] = _menos2logl(xx, casos, lg, _real(w[2], 2), _real(w[3], 3)) + ((np.log(_real(w[1], 1)) - m) / s) ** 2
        g[i] = (v[1] - v[0]) / (b[i] - a[i])
    return q, g


def qg(u, casos, zona, fija_re=False):
    casos = np.asarray(casos, dtype=np.int64)
    lo, hi = np.array([c[0] for c in z07.CAJA]), np.array([c[1] for c in z07.CAJA])
    m, s = z07.PREVIA[zona]
    return q_y_grad(np.asarray(u, dtype=float), casos, gammaln(casos + 1.0), float(z07.N), m, s, lo, hi, fija_re)


def mini(f, u, caja):
    r = minimize(f, u, jac=True, method="L-BFGS-B", bounds=caja, options={"maxiter": 500, "ftol": 1e-11, "gtol": 1e-4})
    return r.x, float(r.fun)


def ajuste_libre(u0, casos, zona):
    return mini(lambda v: qg(v, casos, zona), np.array(u0), z07.CAJA)


def ajuste_re_fijo(u_re, resto, casos, zona):
    def f(v):
        q, g = qg(np.r_[u_re, v], casos, zona, True)
        return q, g[1:]
    return mini(f, np.array(resto), z07.CAJA[1:])


def ajuste_comun(ua, ub, ca, cb):
    def f(v):
        (qa, ga), (qb, gb) = qg(v[:5], ca, "A"), qg(np.r_[v[0], v[5:]], cb, "B")
        return qa + qb, np.r_[ga[0] + gb[0], ga[1:], gb[1:]]
    return mini(f, np.r_[(ua[0] + ub[0]) / 2, ua[1:], ub[1:]], z07.CAJA[:1] + z07.CAJA[1:] * 2)[1]


def qg_r(r, v, casos, zona):
    """Q con Re = 1 + r T / 7. Devuelve Q, dQ/dr y el gradiente en `v`, por la regla de la cadena."""
    T = _real(v[0], 1)
    re = 1 + r * T / 7
    dentro = 0.5 < re < 10.0
    re = min(max(re, 0.5), 10.0)
    ancho = SUP[0] - INF[0]
    q, g = qg(np.r_[(np.log(re) - INF[0]) / ancho, v], casos, zona)
    gr = g[0] * T / 7 / re / ancho if dentro else 0.0
    h = g[1:].copy()
    h[0] += g[0] * r / 7 / re / ancho * T * (SUP[1] - INF[1]) if dentro else 0.0
    return q, gr, h


def ajuste_r_fija(r, resto, casos, zona):
    def f(v):
        q, _, h = qg_r(r, v, casos, zona)
        return q, h
    return mini(f, np.array(resto), z07.CAJA[1:])


def instalar(z08):
    def r_comun(ua, ub, ca, cb):
        def f(v):
            (qa, ra, ga), (qb, rb, gb) = qg_r(v[0], v[1:5], ca, "A"), qg_r(v[0], v[5:], cb, "B")
            return qa + qb, np.r_[ra + rb, ga, gb]
        return mini(f, np.r_[(z08.velocidad(ua) + z08.velocidad(ub)) / 2, ua[1:], ub[1:]], [z08.R_CAJA] + z07.CAJA[1:] * 2)[1]
    z07.ajuste_libre, z07.ajuste_re_fijo, z07.ajuste_comun = ajuste_libre, ajuste_re_fijo, ajuste_comun
    z08.ajuste_r_fija, z08.ajuste_r_comun = ajuste_r_fija, r_comun
