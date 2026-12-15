# lizarralde2020sensitivity

**Referencia.** Lizarralde-Bejarano, D. P., Rojas-Díaz, D., Arboleda-Sánchez, S., y Puerta-Yepes, M. E. (2020). Sensitivity, uncertainty and identifiability analyses to define a dengue transmission model with real data of an endemic municipality of Colombia. *PLoS ONE*, 15(3), e0229668.

- DOI: 10.1371/journal.pone.0229668
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC7065780 (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto completo en HTML (PMC), sin las figuras ni el material suplementario.
- R₀ lleva raíz cuadrada (ecuación 15). Revisada por el testigo y corregida el 2026-12-15; fórmulas en `docs/encargos/2026-12-15_bibliografia_TESTIGO_P1.md`.

## Resumen propio

- **Pregunta:** cuál de tres modelos de distinta complejidad conviene cuando el único dato es el número de casos notificados.
- **Región y periodo:** Bello (Antioquia), de la semana epidemiológica 49 de 2009 a la 7 de 2011.
- **Datos:** casos notificados por semana, acumulados; 1880 en total.
- **Modelo:** humanos SEIR y mosquitos SEI. Los tres modelos solo difieren en la fase inmadura del mosquito: huevo, larva y pupa (modelo 1), una sola fase acuática (modelo 2) o ninguna, con entrada constante de hembras adultas (modelo 3).
- **Ecuaciones humanas:** dHs/dt = μh·H − βh·(Mi/M)·Hs − μh·Hs; dHe/dt = βh·(Mi/M)·Hs − (θh + μh)·He; dHi/dt = θh·He − (γh + μh)·Hi; dHr/dt = γh·Hi − μh·Hr.
- **Estimación:** mínimos cuadrados en MATLAB (`lsqcurvefit`, región de confianza reflectiva) con 1000 puntos de arranque por hipercubo latino. Se conservan los ajustes cuyo costo no supera 1,01 veces el mejor: 136, 158 y 476 para los modelos 1, 2 y 3. Integrador: ODE45.
- **Altitud o temperatura:** no están en el modelo; las variables climáticas quedan como trabajo futuro.
- **Hallazgo principal:** con solo casos acumulados, los autores prefieren el modelo más simple (el 3, sin fase inmadura). Hs0, Me0 y βh resultan difíciles de identificar en los tres. Aun sin ruido, hay que fijar 4, 3 y 1 parámetros en los modelos 1, 2 y 3 para que sean identificables.

## Datos para las decisiones de la torre

- **Forma de la incidencia:** normalizada. En humanos, βh·Hs·Mi/M (divide por el total de mosquitos); en mosquitos, βm·Ms·Hi/H (divide por el total de humanos).
- **Qué es N:** no usa la letra N. H es la población humana total, constante; M es el total de hembras adultas, variable. H no se fija: es la suma de los iniciales estimados, entre 383 000 y 399 000 en los mejores ajustes.
- **Incluye mosquito:** sí (Ms, Me, Mi, y fase inmadura en dos de los tres modelos).
- **Qué se compara con los casos:** una variable añadida para los casos acumulados, Hit, ligada al paso de expuestos a infectados. Es dHit/dt = θh·He: el artículo la imprime sin el punto, pero el código la define como derivada. Acumula los que pasan a ser infecciosos porque el dato semanal son casos nuevos, no infectados presentes.
- **Condiciones iniciales:** casi todas estimadas. Hi0 se fija; Me0 se fija después en 44,6 para el modelo 3. Hi0 = 8. Hr0 se busca entre 81 405 y 158 809: supone entre 20 y 39 % de inmunes.
- **Unidad de tiempo:** semana.
- **Lugar y periodo:** Bello, semana 49 de 2009 a semana 7 de 2011.
- **Método de estimación:** mínimos cuadrados con arranques múltiples. No es máxima verosimilitud.
- **β (por semana), mejor ajuste / mediana de los ajustes conservados:**

  | | Modelo 1 | Modelo 2 | Modelo 3 |
  |---|---|---|---|
  | βh | 2,378 / 0,802 | 2,444 / 0,832 | 1,717 / 1,092 |
  | βm | 0,104 / 0,365 | 0,097 / 0,326 | 0,134 / 0,226 |

- **γ (por semana):** γh = 1,750 en el mejor ajuste de los tres modelos, que es el límite superior del intervalo permitido (0,5 a 1,75).
- **R₀:** el texto afirma que ninguna de las 1000 estimaciones supera 1. En el muestreo global de parámetros, en cambio, la mediana queda entre 2 y 5. Los autores lo atribuyen a que el ajuste arranca con 1 200 000 mosquitos, el tope del intervalo, muy lejos del equilibrio, y advierten que este R₀ no es apropiado en ese caso. El muestreo global son 100 000 combinaciones al azar, sin datos. El texto dice 0,5 a 0,6, pero su fórmula y su código dan 0,7 a 0,8: no citar ese rango.

## Por qué sirve

Es el único estudio colombiano encontrado que revisa de frente qué parámetros se pueden estimar con solo casos notificados. Muestra dos señales que conviene vigilar: un γ pegado al borde de su intervalo y un R₀ menor que 1 en un brote real, causado por una población inicial de mosquitos muy alta.
