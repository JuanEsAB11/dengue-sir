# stocks2020model

**Referencia.** Stocks, T., Britton, T., y Höhle, M. (2020). Model selection and parameter estimation for dynamic epidemic models via iterated filtering: application to rotavirus in Germany. *Biostatistics*, 21(3), 400-416.

- DOI: 10.1093/biostatistics/kxy057
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC7307980/ (2026-12-15)
- Tipo: artículo de revista. Salió en línea en septiembre de 2018; el número es de julio de 2020.
- **Qué se verificó:** texto en HTML casi completo, leído mediante el extracto automático de la herramienta. Las ecuaciones y los AIC son imágenes y no se leyeron. Tampoco el suplemento.

## Resumen propio

- **Pregunta:** cuánta variabilidad hay que poner en la transmisión y cuánta en la notificación para describir bien una serie de casos.
- **Región y periodo:** Alemania, de 2001 a 2008.
- **Datos:** casos semanales notificados de rotavirus, en tres grupos de edad.
- **Modelo:** SIRS (los recuperados vuelven a ser susceptibles) por edad, en versión de ecuaciones diferenciales y en dos versiones con azar.
- **Ecuaciones:** transcritas por el testigo en `docs/encargos/2026-12-15_bibliografia_TESTIGO_P3.md`. El contagio se divide por N.
- **Estimación:** máxima verosimilitud, con el paquete pomp de R.
- **Altitud o temperatura:** en lo leído no aparecen.
- **Hallazgo principal:** de los cuatro modelos ajustados, el mejor según la verosimilitud y el AIC es el que tiene variabilidad extra tanto en la transmisión como en la notificación.

## Datos para las decisiones de la torre

- **Distribución de los casos y verosimilitud:** compara Poisson con binomial negativa. Explica que Poisson es la primera opción natural, pero que estos datos varían más que su media, y por eso pasa a la binomial negativa. La binomial negativa tiene media μ y varianza μ + θμ².
- **Comparación directa con ecuaciones diferenciales (tabla 2, extracto automático):**

  | Modelo | Intervalo de predicción del 95 %: datos que cubre | R₀ (IC 95 %) |
  |---|---|---|
  | Ecuaciones + Poisson | 8,8 % | 1,065 (1,065 a 1,066) |
  | Ecuaciones + binomial negativa | 96,2 % | 1,052 (1,021 a 1,083) |
  | Azar en la transmisión y en la notificación | 96,5 % | 1,004 (0,986 a 1,027) |

- **Fracción notificada:** no la estima. La toma de otro trabajo (Weidemann y otros, 2013) y corrige los datos con ella: 4,3 % y 19,0 % según la región hasta 2004; 6,3 % y 24,1 % desde 2005. Multiplica los datos antes de ajustar, lo que por sí solo aumenta la dispersión y perjudica a Poisson (deducción).
- **Qué se compara con los casos:** los contagios nuevos de cada semana.
- **Qué es N:** la población del país, unos 80 millones, tomada de la estadística oficial.
- **Condiciones iniciales:** fijas; γ también se fija, en 1 por semana. El detalle está en el apéndice C, sin leer. El texto dice que los valores de arranque se escogieron con cuidado.
- **Qué no se puede separar:** con casos sumados por semana no se distinguen los periodos de latencia e infección. En sus simulaciones sí logran separar los dos ruidos, el de transmisión y el de notificación.
- **Intervalos:** perfil de verosimilitud e inversión de la prueba de Wilks en la versión de ecuaciones diferenciales.
- **Optimizador y máximos locales:** la función `traj.match` de pomp, que usa `optim` de R. Advierte que los algoritmos son «very sensitive to starting values of parameters».
- **Integrador:** Runge-Kutta. Orden y paso: no aparecen en lo leído.

## Dudas

- El testigo cotejó la tabla 2 completa: las cifras de arriba son correctas. Falta en ella un cuarto modelo, con azar demográfico y binomial negativa (cubre 90,6 %, R₀ = 1,000). Revisada por el testigo y corregida el 2026-12-15.

## Por qué sirve

Es la comparación más directa que se encontró entre Poisson y binomial negativa con el mismo modelo de ecuaciones diferenciales y casos semanales. Muestra que Poisson puede dar intervalos engañosamente estrechos para R₀.
