# catano2023disturbances

**Referencia.** Catano-Lopez, A., Rojas-Diaz, D., y Vélez, C. M. (2023). The Influence of Anthropogenic and Environmental Disturbances on Parameter Estimation of a Dengue Transmission Model. *Tropical Medicine and Infectious Disease*, 8(1), 5.

- DOI: 10.3390/tropicalmed8010005
- Enlaces abiertos: https://pmc.ncbi.nlm.nih.gov/articles/PMC9861738/ y https://mdpi.com/2414-6366/8/1/5 (2026-12-15)
- Tipo: artículo de revista. En línea desde el 22 de diciembre de 2022; el número es de enero de 2023.
- **Qué se verificó:** texto completo en HTML, sin figuras.
- Revisada por el testigo y corregida el 2026-12-15; fórmulas en `docs/encargos/2026-12-15_bibliografia_TESTIGO_P1.md`.

## Resumen propio

- **Pregunta:** si añadir perturbaciones en pulso a la mortalidad del mosquito (fumigación, cambios ambientales) permite ajustar un mismo modelo a brotes consecutivos.
- **Región y periodo:** Bello (Antioquia), de la semana 48 de 2009 a la 52 de 2014 (265 semanas, dos brotes).
- **Datos:** casos confirmados por semana, del SIVIGILA.
- **Modelo:** diez ecuaciones. Humanos SEIR, mosquitos adultos SEI y fases de huevo, larva y pupa.
- **Ecuaciones humanas (sin vacuna):** dHs/dt = μh·H − βh·Mi·Hs/M − μh·Hs; dHe/dt = βh·Mi·Hs/M − (θh + μh)·He; dHi/dt = θh·He − (γh + μh)·Hi; dHr/dt = γh·Hi − μh·Hr.
- **Casos comparados:** A, sin pulso (93 semanas, un brote); B, un pulso (las mismas 93 semanas); C, cuatro pulsos (265 semanas, dos brotes).
- **Estimación:** mínimos cuadrados no lineales en MATLAB (región de confianza reflectiva), con muchos arranques: 2420, 1400 y 640. Se toma la mediana de los ajustes cuyo costo queda a menos del 5 % del mínimo.
- **Altitud o temperatura:** solo como contexto del lugar (1450 m s. n. m.; 21,7 °C de media). No entran en las ecuaciones; lo ambiental se representa con los pulsos.
- **Hallazgo principal:** con los pulsos, el modelo reproduce brotes seguidos y el comportamiento endémico. Para el segundo brote necesita un pulso que vuelve negativa la mortalidad del mosquito.

## Datos para las decisiones de la torre

- **Forma de la incidencia:** normalizada. En humanos, βh·Hs·Mi/M; en mosquitos, βm·Ms·Hi/H.
- **Qué es N:** no usa la letra N. H es la población humana total, constante; M = Ms + Me + Mi, variable. En el código H es la suma de los compartimentos: 358 008, 160 018 y 180 030 en los casos A, B y C, no los 407 000 habitantes de Bello. De hecho estima una población expuesta.
- **Incluye mosquito:** sí, con fase inmadura.
- **Qué se compara con los casos:** Hi, los infectados presentes, contra los casos notificados de cada semana. No se encontró una discusión de la diferencia entre infectados presentes y casos nuevos.
- **Condiciones iniciales:** Hi(0) = 8 y Hr(0) = 0 fijas; las demás, estimadas (Hs(0) = 358 000, 160 000 y 180 000 en los casos A, B y C).
- **Unidad de tiempo:** semana.
- **Lugar y periodo:** Bello, semana 48 de 2009 a semana 52 de 2014.
- **Método de estimación:** mínimos cuadrados con arranques múltiples. No es máxima verosimilitud. El subregistro no se modela de forma explícita; se usa un umbral de incertidumbre del 30 %.
- **Valores nominales (por semana):**

  | | Caso A | Caso B | Caso C |
  |---|---|---|---|
  | βh | 0,227 | 1,43 | 1,43 |
  | βm | 0,040 | 1,52 | 2,02 |
  | γh | 0,328 | 1,69 | 1,65 |

- **R₀:** da la expresión con raíz (ecuación A1), sin valores. Con la tabla 2 salen 0,24, 0,99 y 0,99 (cálculo del testigo).
- **Datos personales:** el repositorio del código incluye registros por persona: **no descargarlos** (regla 4).

## Por qué sirve

Usa la misma fuente de datos que el proyecto, por semana y en un municipio andino. Entre los casos A y B, con las mismas 93 semanas, añadir un solo pulso multiplica γ por cinco (aunque el ajuste sin pulso quedó con varios parámetros en el borde): los valores dependen mucho de lo que se incluya en el modelo.
