# siraj2017temperature

**Referencia.** Siraj, A. S., Oidtman, R. J., Huber, J. H., Kraemer, M. U. G., Brady, O. J., Johansson, M. A., y Perkins, T. A. (2017). Temperature modulates dengue virus epidemic growth rates through its effects on reproduction numbers and generation intervals. *PLoS Neglected Tropical Diseases*, 11(7), e0005797.

- DOI: 10.1371/journal.pntd.0005797
- Enlace abierto: https://journals.plos.org/plosntds/article?id=10.1371/journal.pntd.0005797 (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto en HTML, salvo los últimos 3858 caracteres de la página, leído mediante el extracto automático de la herramienta. Las ecuaciones 1 y 2 y las figuras son imágenes y no se leyeron.

## Resumen propio

- **Pregunta:** cómo cambia con la temperatura la velocidad de crecimiento de una epidemia de dengue, a través del número de reproducción y del tiempo entre contagios.
- **Región y periodo:** modelo general; mapas con clima de 1950 a 2000 y proyecciones de 2040 a 2060.
- **Datos:** parámetros tomados de otros trabajos. No ajusta casos.
- **Modelo:** el tiempo entre contagios es la suma de cuatro tiempos al azar, combinados por convolución. Después lo une con R₀ mediante la relación de Wallinga y Lipsitch (2007) para obtener la velocidad de crecimiento.
- **Estimación:** ninguna con casos; 1000 muestras de Monte Carlo para la incertidumbre.
- **Altitud o temperatura:** la temperatura es la variable central. La altitud no aparece en lo leído.
- **Hallazgo principal:** el tiempo medio entre contagios baja de 30 a 15 días al pasar de 25 a 35 °C.

## Datos para la decisión 17 (valor de γ)

- **Qué mide:** tiempo entre contagios, de persona a persona (contagio a contagio), por dos picaduras del mismo mosquito.
- **Qué incluye:**

  | Etapa | Forma y valores (texto de métodos) |
  |---|---|
  | Incubación intrínseca (humana) | lognormal, media 5,97 días, desviación 1,64 |
  | De la persona al mosquito | curva normal ajustada a otro trabajo; valores por confirmar |
  | Incubación extrínseca (mosquito) | lognormal; parámetro de escala e^(2,9 − 0,08·T), con T en °C, y de forma 4,9; tomada de `chan2012incubation` |
  | Del mosquito a la persona | vida restante del mosquito, exponencial; mortalidad media en campo de 0,115 por día |

- **Espera hasta la picadura:** no es una etapa aparte. El paso del mosquito a la persona es la vida que le queda al mosquito (unos 9 días por debajo de 30 °C) y la tasa de picadura solo entra en R₀.
- **Media:** 30 días a 25 °C y 15 días a 35 °C (texto de resultados). En semanas⁻¹, 7/30 = 0,23 y 7/15 = 0,47 (conversión propia).
- **Moda:** unos 16 días entre 28 y 32 °C (texto de la discusión). La moda es menor que la media: no son comparables.
- **Dispersión:** no hay desviación ni intervalo en el texto. Con sus etapas, el testigo calcula κ de 0,14 a 0,21 entre 22 y 30 °C, muy lejos del κ = 1 del SIR. Los autores hallan que un intervalo fijo aproxima mejor la velocidad de crecimiento que uno exponencial, con media de 16 días o según la temperatura (figura 5). Con 8 °C de variación diaria, la media se acorta.
- **Otras temperaturas (media, leída en la figura 2B por el testigo, con error de medio día):** 22 °C, 40 días; 23 °C, 35; 24 °C, 31,5; 25 °C, 28,7; 28 °C, 23,3; 30 °C, 21,1; 32 °C, 19,1; 35 °C, 14,8.
- **Temperaturas de 1000 a 2000 m en Colombia:** la figura 2B empieza en 22 °C, con una media de unos 40 días. Por debajo no hay valores. Suma la incubación completa sin descontar los mosquitos que mueren antes; al descontarlos, el testigo calcula unos 32 días a 22 °C (deducción).
- **Código abierto:** https://github.com/asiraj-nd/arbotemp (abierto el 2026-12-15; solo se miró la lista de archivos y la demostración, no se descargó ni se corrió).

## Dudas

- El «parámetro de escala» e^(2,9 − 0,08·T) es la media del logaritmo del tiempo, y 4,9 es la precisión (tabla 1 de Chan). Con esos coeficientes redondeados da 13 días a 25 °C, como su figura 2A, y no los 15 publicados por Chan. Ver el cálculo en `chan2012incubation`.
- Los autores reconocen que hay pocos datos para validar sus cálculos de forma independiente. Solo comparan la moda con los 15 a 17 días de Tailandia (`aldstadt2012space`).

## Por qué sirve

Construye el tiempo entre contagios etapa por etapa y en función de la temperatura, con la vida del mosquito incluida. Respalda la sospecha de que ese tiempo es más largo en zonas más frescas, aunque sin cifras publicadas en el texto por debajo de 25 °C.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_gamma_TESTIGO.md`.
