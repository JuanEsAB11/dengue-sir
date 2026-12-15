# park2019practical

**Referencia.** Park, S. W., Champredon, D., Weitz, J. S., y Dushoff, J. (2019). A practical generation-interval-based approach to inferring the strength of epidemics from their speed. *Epidemics*, 27, 12-18.

- DOI: 10.1016/j.epidem.2018.12.002
- Enlaces (2026-12-15): preprint abierto, https://www.biorxiv.org/content/10.1101/312397v2.full; datos de la versión publicada en https://api.crossref.org/works/10.1016/j.epidem.2018.12.002
- Tipo: artículo de revista.
- **Qué se verificó:** el texto en HTML del **preprint** (versión 2, de 2018), leído mediante el extracto automático de la herramienta en dos consultas. La fórmula general es la ecuación 6 del preprint, leída en la imagen por el testigo; los casos κ = 1 y κ → 0 están en el texto. No se leyó la versión de la revista ni la tabla 2.

## Resumen propio

- **Pregunta:** cómo pasar de la velocidad con que crece un brote a su número de reproducción, usando solo la media y la variación del tiempo entre contagios.
- **Región y periodo:** no aplica; ejemplos de ébola, sarampión y rabia.
- **Datos:** parámetros publicados de esas tres enfermedades.
- **Modelo:** relación de Euler-Lotka, con el tiempo entre contagios aproximado por una gamma.
- **Estimación:** por momentos (media y variación) y por máxima verosimilitud, comparadas.
- **Altitud o temperatura:** no.
- **Hallazgo principal:** la media y el coeficiente de variación bastan casi siempre para una buena aproximación. Con intervalos muy variables, como en la rabia, falla más.

## Datos para la decisión 17 (valor de γ)

- **Definición de tiempo entre contagios:** desde que una persona se contagia hasta que contagia a otra.
- **Fórmulas (reconstruidas):** con r la velocidad de crecimiento, G la media del intervalo y κ el cuadrado de su coeficiente de variación:

  | Caso | Relación |
  |---|---|
  | General (gamma) | R = (1 + κ·r·G)^(1/κ) |
  | κ = 1, intervalo exponencial, como en el SIR clásico | R = 1 + r·G |
  | κ → 0, todos los intervalos iguales | R = exp(r·G) |

- **Qué error se comete con el SIR:** para la misma r y la misma G, la exponencial da el valor más bajo de los tres casos y el intervalo fijo, el más alto. Las dos son aproximaciones extremas.
- **Qué implica aquí (deducción):**
  - El SIR del proyecto tiene κ = 1 y G = 1/γ, así que R = 1 + r/γ al inicio.
  - Si se fija un 1/γ más corto que el real, R sale más bajo.
  - Aun con la media correcta, si el intervalo del dengue varía menos que una exponencial, el SIR da un R más bajo que el real.
  - Dos zonas con la misma r y distinta G tienen distinto R. Usar el mismo γ ocultaría esa diferencia o crearía una falsa.
- **Vectores:** en lo leído no habla de enfermedades transmitidas por mosquitos.
- **Temperaturas de 1000 a 2000 m en Colombia:** no aplica.

## Dudas

- La relación describe la fase de crecimiento inicial. Un ajuste a la curva completa, como el del proyecto, usa además la bajada, y el sesgo puede ser distinto.
- La referencia clásica de esta relación es Wallinga y Lipsitch (2007, DOI 10.1098/rspb.2006.3754). No se pudo abrir el texto: por confirmar.

## Por qué sirve

Da la fórmula que une crecimiento, tiempo entre contagios y número de reproducción, e identifica el SIR como un caso extremo. Permite calcular cuánto cambia R al cambiar el γ fijo.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_gamma_TESTIGO.md`.
