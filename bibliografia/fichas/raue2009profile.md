# raue2009profile

**Referencia.** Raue, A., Kreutz, C., Maiwald, T., Bachmann, J., Schilling, M., Klingmüller, U., y Timmer, J. (2009). Structural and practical identifiability analysis of partially observed dynamical models by exploiting the profile likelihood. *Bioinformatics*, 25(15), 1923-1929.

- DOI: 10.1093/bioinformatics/btp358
- Enlace abierto: https://academic.oup.com/bioinformatics/article/25/15/1923/213246 (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** las secciones 2 y 4 y las ecuaciones 5 a 10, en el PDF; el resto, en HTML con el extracto automático. Sin leer, el suplemento.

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

## Fórmulas cotejadas con el PDF

Leídas el 2026-12-15 en el PDF que aportó JuanEs (páginas 1924 y 1925), con un extractor de texto:

- **Ecuación 6:** χ²(θ) = const − 2·log L(θ). Por eso el umbral va sobre **−2·log L**, no sobre log L.
- **Ecuación 7, intervalo aproximado:** θ̂ᵢ ± √(χ²(α, df)·Cᵢᵢ), con covarianza **C = 2·H⁻¹**, donde H es la matriz
  de segundas derivadas de χ². La raíz no se ve en el texto extraído; la exige la fórmula estándar.
- **Ecuación 8, intervalo por verosimilitud:** {θ : χ²(θ) − χ²(θ̂) < Δ}, con Δ = χ²(α, df). Con df = 1 vale para
  cada parámetro por separado; con df = número de parámetros, para todos a la vez.
- **Ecuación 10, perfil:** χ²PL(θᵢ) = mínimo de χ²(θ) sobre todos los demás parámetros θⱼ, con j ≠ i.
- Al 95 % y con un grado de libertad, Δ = 3,84 (valor estándar, no del artículo).
- Trabaja con los parámetros en logaritmo. Advierte que el intervalo aproximado siempre sale finito, y por
  eso no sirve para detectar parámetros que los datos no determinan.

## Dudas

- El suplemento, con el algoritmo para calcular el perfil, no se ha leído.

## Por qué sirve

Es la referencia clásica del perfil de verosimilitud en modelos de ecuaciones diferenciales. Da el procedimiento para calcular intervalos de β, γ y R₀ y para saber si los datos alcanzan.
