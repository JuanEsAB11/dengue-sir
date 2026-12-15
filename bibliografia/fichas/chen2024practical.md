# chen2024practical

**Referencia.** Chen, Q. Y., Rapti, Z., Drossinos, Y., Cuevas-Maraver, J., Kevrekidis, G. A., y Kevrekidis, P. G. (2024). Practical identifiability and parameter estimation of compartmental epidemiological models. arXiv:2406.17827.

- DOI: 10.48550/arXiv.2406.17827 (el que asigna arXiv)
- Enlaces abiertos: https://arxiv.org/abs/2406.17827 (datos de la referencia) y https://arxiv.org/html/2406.17827v1 (texto) (2026-12-15)
- Tipo: artículo de revista, leído en su preprint (arXiv v1, 2024): *Proceedings of the Royal Society A*, 482(2348), 20251080, 2026, DOI 10.1098/rspa.2025.1080. Cotejar las cifras con la versión publicada.
- **Qué se verificó:** texto en HTML, en dos lecturas, mediante el extracto automático de la herramienta.

## Resumen propio

- **Pregunta:** qué tan bien se recuperan los parámetros de un modelo epidémico según el método de estimación, el ruido y lo que se sepa de las condiciones iniciales.
- **Región y periodo:** ninguno; usa datos simulados.
- **Datos:** infectados del modelo SEIR con ruido del 5 %, y muertes acumuladas de un modelo mayor con ruido del 30 %.
- **Modelo:** SEIR y EAIHRD (añade asintomáticos, hospitalizados y muertos), en ecuaciones diferenciales.
- **Ecuaciones:** por confirmar en el PDF.
- **Estimación:** mínimos cuadrados, máxima verosimilitud, máximo a posteriori y MCMC.
- **Altitud o temperatura:** no aparecen en lo leído.
- **Hallazgo principal:** MCMC resulta en conjunto más robusto que los tres métodos que buscan un óptimo, aunque los autores advierten que puede no ser un resultado universal.

## Datos para las decisiones de la torre

- **Optimización o inferencia:** compara las dos: optimización (con remuestreo para obtener dispersión) e inferencia bayesiana por MCMC. **No usa optimización bayesiana.**
- **Qué función se optimiza:** verosimilitud normal con error relativo, cuyo ruido también se estima; para mínimos cuadrados, errores en logaritmo o relativos. La verosimilitud no usa Poisson ni binomial negativa. En el ruido del remuestreo sí compararon normal, Poisson, binomial negativa y log-normal, y dicen no hallar diferencias de fondo, sin mostrar los números.
- **Número de parámetros e intervalos:** en el SEIR, β de 0,01 a 1,5; γ y σ de 0,001 a 1; E(0) de 10 a 4.000; S(0) fijo o acotado. En el otro modelo, siete parámetros más condiciones iniciales.
- **Costo de cada evaluación:** no lo dice lo leído.
- **Número de evaluaciones:** no lo dice. Usan diez arranques al azar y se quedan con el de menor error; 200 juegos de estimaciones por caso.
- **Qué resultó:**
  - SEIR: con datos que pasan del pico y S(0) fijo en su valor verdadero, todos los métodos son aceptables. Con S(0) libre en un intervalo, ninguno, ni MCMC, deja el σ verdadero en su rango central del 50 %. Antes del pico, la calidad de σ cambia mucho.
  - Modelo mayor: los tres métodos de óptimo dejan el valor verdadero de un parámetro (F) fuera de su rango central del 50 %. Solo MCMC lo estima de forma aceptable, y solo si se conoce una condición inicial.
- **Ruido en el objetivo:** los datos tienen ruido; el modelo es determinista.
- **Programa:** el optimizador no se nombra en lo leído. MCMC con el algoritmo t-walk y dos cadenas.
- **Intervalos para los parámetros:** sí: remuestreo para los métodos de óptimo y muestras de la cadena para MCMC. Advierten que el resultado del remuestreo depende mucho del ruido que se le ponga.
- **Limitaciones declaradas:** datos simulados; el ruido del remuestreo se escogió a ojo; MCMC toma tiempo de implementar.

## Dudas

- Los límites y porcentajes vienen del extracto automático: cotejar con el PDF.

## Por qué sirve

Compara de frente máxima verosimilitud y MCMC en un modelo del tamaño del nuestro. También muestra que tener datos de después del pico puede pesar más que el método elegido.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_bibliografia_TESTIGO_P4.md`.
