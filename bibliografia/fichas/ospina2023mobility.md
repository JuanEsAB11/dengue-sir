# ospina2023mobility

**Referencia.** Ospina-Aguirre, C., Soriano-Paños, D., Olivar-Tost, G., Galindo-González, C. C., Gómez-Gardeñes, J., y Osorio, G. (2023). Effects of human mobility on the spread of Dengue in the region of Caldas, Colombia. *PLoS Neglected Tropical Diseases*, 17(11), e0011087.

- DOI: 10.1371/journal.pntd.0011087
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC10703399 (2026-12-15)
- Tipo: artículo de revista. Existe un preprint previo en medRxiv (10.1101/2023.01.10.23284416), que no se abrió.
- **Qué se verificó:** texto completo en HTML, sin figuras ni el suplemento S1, donde están las tablas con los datos por municipio. Revisada por el testigo y corregida el 2026-12-15; fórmulas en `docs/encargos/2026-12-15_bibliografia_TESTIGO_P1.md`.

## Resumen propio

- **Pregunta:** cómo influye el movimiento de personas entre municipios en la propagación del dengue en Caldas.
- **Región y periodo:** departamento de Caldas. La red tiene 33 nodos y el departamento 27 municipios; los otros seis son municipios vecinos de otros departamentos. Validación con 2015; los cuatro municipios con más casos entre 2015 y 2019 se usan para probar restricciones.
- **Datos:** casos anuales notificados por las autoridades locales de salud, población municipal, índice de infestación domiciliaria y temperatura media. En 2015 hubo 1033 casos en el departamento según la conclusión (la sección 3.2 llama 1033 a lo simulado).
- **Modelo:** SIR en humanos y SI en mosquitos, acoplado a una red de movilidad.
- **Ecuaciones de un solo municipio:** dSh/dt = Λh − β·λh·(Im/Nh)·Sh − δh·Sh; dIh/dt = β·λh·(Im/Nh)·Sh − μ·Ih − δh·Ih; dRh/dt = μ·Ih − δh·Rh; dSm/dt = Λm − β·λm·(Ih/Nh)·Sm − δm·Sm; dIm/dt = β·λm·(Ih/Nh)·Sm − δm·Im.
- **Estimación:** descenso de gradiente sobre el error entre la incidencia simulada de un año y los casos notificados. El texto principal no lista con claridad qué parámetros se ajustan; sí dice que se calibran los mosquitos infectados en época de lluvias.
- **Altitud o temperatura:** la temperatura media del municipio, constante en la simulación, determina la tasa de picadura, las probabilidades de transmisión y la mortalidad del mosquito. La altitud solo describe el departamento (de 170 a 5400 m s. n. m.).
- **Hallazgo principal:** el modelo, ya calibrado, reproduce la distribución de casos de 2015 entre municipios; no está claro que sea una prueba independiente (deducción). Aislar toda la red aumenta los casos 2,36 %; aislar solo La Dorada los reduce cerca de 2,5 %.

## Datos para las decisiones de la torre

- **Forma de la incidencia:** dividida por Nh, la población humana, en las dos direcciones del contagio.
- **Qué es N:** Nh = Sh + Ih + Rh, población del municipio. En la red se usa una población efectiva, que cuenta a quienes se desplazan.
- **Incluye mosquito:** sí (Sm, Im), sin fase inmadura ni expuestos.
- **Qué se compara con los casos:** la incidencia simulada acumulada en un año, por municipio. No ajusta la curva semanal.
- **Condiciones iniciales:** el texto principal no da las de Caldas y remite al suplemento S1: por confirmar.
- **Unidad de tiempo:** día; simulaciones de 365 días.
- **Lugar y periodo:** Caldas; validación con 2015.
- **Método de estimación:** descenso de gradiente sobre un error. No es máxima verosimilitud.
- **β:** aquí es la tasa de picadura, no la de contagio. Depende de la temperatura; la versión web imprime β(T) = 0,0043·T + 0,00943 por día entre 12,4 y 32 °C. Es una errata: la fuente original (10.1371/journal.pone.0089783, ecuación 2) dice 0,0043·T + 0,0943, que sí da 0,228 a 31 °C. Se midió entre 21 y 32 °C (R² = 0,08) y se extendió hasta 12,4 °C.
- **γ:** la recuperación se llama μ y se fija en 0,32288 por día, tomada de otro trabajo.
- **R₀:** no da un valor. Define un umbral ρ (mayor que 1, hay brote).

## Por qué sirve

Es el único artículo encontrado que modela un departamento completo, municipio por municipio y con temperatura. También deja ver el riesgo de comparar letras entre artículos: su β y su μ no son los del SIR del proyecto.
