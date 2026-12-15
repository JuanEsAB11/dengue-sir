# raue2009profile

**Referencia.** Raue, A., Kreutz, C., Maiwald, T., Bachmann, J., Schilling, M., Klingmüller, U., y Timmer, J. (2009). Structural and practical identifiability analysis of partially observed dynamical models by exploiting the profile likelihood. *Bioinformatics*, 25(15), 1923-1929.

- DOI: 10.1093/bioinformatics/btp358
- Enlace abierto: https://academic.oup.com/bioinformatics/article/25/15/1923/213246 (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto en HTML, salvo el último quinto de la página (unos 25 000 de 125 000 caracteres) y el suplemento, leído mediante el extracto automático de la herramienta. Las fórmulas son imágenes.

## Resumen propio

- **Pregunta:** cómo saber qué parámetros de un modelo de ecuaciones diferenciales se pueden estimar cuando solo se observa una parte del sistema.
- **Región y periodo:** no aplica; es biología celular.
- **Datos:** mediciones de una vía de señales dentro de la célula.
- **Modelo:** ecuaciones diferenciales generales. No es epidemiológico.
- **Estimación:** máxima verosimilitud con errores normales, que equivale a mínimos cuadrados ponderados.
- **Altitud o temperatura:** no aplica.
- **Hallazgo principal:** el perfil de verosimilitud detecta los dos tipos de problema. Si es plano, hay infinitas combinaciones equivalentes; si tiene un mínimo pero no sube lo suficiente, faltan datos.

## Datos para las decisiones de la torre

- **Distribución de los casos y verosimilitud:** errores normales. No trata conteos.
- **Fracción notificada y N:** no aplica. El caso parecido es un producto de dos parámetros del que solo se conoce el resultado (da el ejemplo θ1·θ2 = 10).
- **Qué se compara con los datos:** cantidades observables que se calculan a partir de los estados del modelo; no tienen que ser los estados mismos.
- **Condiciones iniciales:** en su ejemplo estima una y fija las otras tres en cero.
- **Qué no se puede separar:**
  - *Estructural:* la fórmula misma repite información. El perfil es plano, el intervalo es infinito, y más datos del mismo tipo no lo arreglan: hay que medir algo nuevo.
  - *Práctica:* hay un mejor valor único, pero el intervalo se extiende sin fin hacia un lado o hacia ambos. Más o mejores datos pueden arreglarlo.
- **Intervalos:** para cada valor de un parámetro se reajustan todos los demás, y se incluyen los valores cuyo aumento de la función de ajuste no pasa de un cuantil de la ji cuadrado. Con un grado de libertad, el intervalo vale para cada parámetro por separado; con tantos grados como parámetros, vale para todos a la vez.
- **Optimizador, máximos locales e integrador:** usa el programa PottersWheel (MATLAB). Los detalles no aparecen en lo leído.

## Dudas

- **Contenido sin cotejar:** el testigo no pudo abrir el artículo (la revista pide un control antirrobots). Solo confirmó la referencia y el resumen. Que el umbral va sobre −2·log L tiene apoyo indirecto en `piazzola2021note` y `kao2018unidentifiability`.
- Las fórmulas 7, 8 y 10 son las que habría que copiar al método, y no se pudieron leer: cotejar con el PDF. En particular, si el umbral se aplica a −2·log L o a log L.

## Por qué sirve

Es la referencia clásica del perfil de verosimilitud en modelos de ecuaciones diferenciales. Da el procedimiento para calcular intervalos de β, γ y R₀ y para saber si los datos alcanzan.
