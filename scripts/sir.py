"""Modelo SIR, integrador RK4 y verosimilitud. Las ecuaciones son las de docs/MODELO.md.

Tiempo en semanas. Todas las funciones aceptan números o arreglos de la misma forma, para
integrar muchos juegos de parámetros a la vez.
"""
import numpy as np
from numba import njit
from scipy.special import gammaln


def derivadas(y, beta, gamma, N):
    """Ecuaciones (1) a (3). y = [S, I, R]."""
    S, I, _ = y
    contagios = beta * S * I / N
    recuperados = gamma * I
    return np.stack([-contagios, contagios - recuperados, recuperados])


def paso_rk4(y, h, beta, gamma, N):
    """Un paso de Runge-Kutta clásico de orden 4, de tamaño h."""
    k1 = derivadas(y, beta, gamma, N)
    k2 = derivadas(y + h / 2 * k1, beta, gamma, N)
    k3 = derivadas(y + h / 2 * k2, beta, gamma, N)
    k4 = derivadas(y + h * k3, beta, gamma, N)
    return y + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)


def integrar(beta, gamma, I0, N, semanas, pasos_por_semana):
    """Estados al final de cada semana: arreglo [semana, (S, I, R), ...], con la semana 0.

    Condiciones iniciales de docs/MODELO.md: R(0) = 0 y S(0) = N - I(0).
    """
    beta, gamma, I0 = np.broadcast_arrays(*(np.asarray(v, dtype=float) for v in (beta, gamma, I0)))
    h = 1.0 / pasos_por_semana
    y = np.stack([N - I0, I0, np.zeros_like(I0)])
    salida = np.empty((semanas + 1,) + y.shape)
    salida[0] = y
    for w in range(1, semanas + 1):
        for _ in range(pasos_por_semana):
            y = paso_rk4(y, h, beta, gamma, N)
        salida[w] = y
    return salida


def contagios_semanales(estados):
    """x_w = S(w-1) - S(w)."""
    return estados[:-1, 0] - estados[1:, 0]


def log_verosimilitud(casos, mu, k):
    """Suma de los logaritmos de la fórmula (7), sobre el primer eje (las semanas).

    Se usa Gamma(c + 1/k) / Gamma(1/k) = k^-c * producto de (1 + k j), con j de 0 a c - 1.
    Es la misma fórmula, pero no pierde precisión cuando k es casi cero, y con k = 0 da
    exactamente Poisson. `casos` son enteros [semana]; `mu` es [semana, ...]; `k`, [...].
    """
    casos = np.asarray(casos)
    mu = np.asarray(mu, dtype=float)
    k = np.asarray(k, dtype=float)
    c = casos.reshape(casos.shape + (1,) * (mu.ndim - 1))
    j = np.arange(casos.max() + 1).reshape((-1,) + (1,) * k.ndim)
    acumulado = np.cumsum(np.log1p(k * j), axis=0)
    acumulado = np.concatenate([np.zeros((1,) + k.shape), acumulado])  # [c] = suma hasta c - 1
    k_seguro = np.where(k > 0, k, 1.0)
    log_base = np.where(k > 0, np.log1p(k * mu) / k_seguro, mu)  # (1/k) log(1 + k mu)
    termino = acumulado[casos] + c * (np.log(mu) - np.log1p(k * mu)) - log_base - gammaln(c + 1.0)
    return termino.sum(axis=0)


@njit
def contagios_semanales_rapido(beta, gamma, I0, N, semanas, pasos_por_semana):
    """Lo mismo que contagios_semanales(integrar(...)) para un solo juego de parámetros.

    numba la compila la primera vez que se usa. No cambia las operaciones ni su orden (sin «fastmath»).
    scripts/04_ajuste_prueba.py comprueba que las dos versiones coinciden.
    """
    h = 1.0 / pasos_por_semana
    medio, sexto = h / 2, h / 6
    b = beta / N
    S, I = N - I0, I0
    x = np.empty(semanas)
    for w in range(semanas):
        S_antes = S
        for _ in range(pasos_por_semana):
            c1 = b * S * I
            i1 = c1 - gamma * I
            s, i = S - medio * c1, I + medio * i1
            c2 = b * s * i
            i2 = c2 - gamma * i
            s, i = S - medio * c2, I + medio * i2
            c3 = b * s * i
            i3 = c3 - gamma * i
            s, i = S - h * c3, I + h * i3
            c4 = b * s * i
            i4 = c4 - gamma * i
            S -= sexto * (c1 + 2 * c2 + 2 * c3 + c4)
            I += sexto * (i1 + 2 * i2 + 2 * i3 + i4)
        x[w] = S_antes - S
    return x
