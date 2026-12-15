# Testigo · Encargo 02: revisión bibliográfica

Fecha: 2026-12-15 · De: subagente `testigo` (no participó en el encargo) · Para: JuanEs
Revisado: `docs/encargos/2026-12-15_bibliografia.md` y su `_REPORTE.md`

## Veredicto

Las cinco referencias existen y ninguna está inventada. Casi todas las cifras que cotejé coinciden con
la fuente. Las cinco necesitan alguna corrección antes de pasar al manuscrito.

| Clave | Veredicto | Lo que más pesa |
|-|-|-|
| `case2023accurately` | Se puede creer con correcciones (menores) | En el ejemplo principal lo peor determinado es β, no S(0) |
| `lopez2019forecasts` | Se puede creer con correcciones (**importantes**) | El DOI no funciona, y el texto completo sí está abierto: es un modelo solo de humanos |
| `raponi2024budgets` | Se puede creer con correcciones | Año y apellido equivocados en el `.bib`; ya hay volumen y páginas |
| `selecciones2026destino` | Se puede creer con correcciones | La revista se contradice sobre los preprints y la ficha no lo avisa |
| `carabali2021assessing` | Se puede creer con correcciones | 2016 no fue el año de mayor notificación en las tres ciudades |

**Qué permite concluir esta muestra.** Son 5 de 47, elegidas al azar. Es buena señal contra las
referencias inventadas y las cifras mal copiadas. No garantiza las otras 42. Como las cinco tuvieron
algo que corregir, lo prudente es esperar correcciones parecidas en las demás y cotejar cada fuente
antes de citarla. La muestra no incluye ninguna fuente de P2 (altitud y temperatura) ni el congreso.

## Cómo se eligieron

Con el Python de `.venv`: claves de `bibliografia/referencias.bib` (47, sin repetir) en orden
alfabético y `random.Random(2026).sample(claves, 5)`. Resultado, en este orden:
`case2023accurately`, `lopez2019forecasts`, `raponi2024budgets`, `selecciones2026destino`,
`carabali2021assessing`. No se cambió ninguna.

## 1. Comprobado, y cómo

### `case2023accurately`
Fuentes: registro de Crossref y texto completo en PMC (PMC10523082).
- Autores, año, título, revista, 10(9) y número 230634: coinciden en `.bib`, ficha y fuente.
- Ecuaciones con −βSI en fracciones; verosimilitud «yt∼Poisson(ηI(t;θ∗))»; «We assumed η = 1000 is
  known»; S(0) verdadero 0,6; I(0) = 0,01 conocida; hasta 30 días; paquete MarginalDivergence.jl.
- La binomial negativa y el integrador no aparecen en el texto, como dice la ficha.
- R₀ y tamaño final «often poorly identified»: correcto.

### `lopez2019forecasts`
Fuentes: PubMed y Europe PMC (PMID 31373583), repositorio de la Universidad Mariana y página de la revista.
- Autores, año, título, revista, 21(2-3) y páginas 38-45: coinciden.
- Los doce valores por trimestre, los datos de 2009 a 2017 y los mínimos cuadrados no lineales:
  coinciden con el resumen.
- La ficha es honesta: dice que solo se leyó el resumen y que el enlace del DOI no se abrió.

### `raponi2024budgets`
Fuentes: Crossref, página de arXiv y texto de la versión 3 en HTML.
- El DOI lleva a ese trabajo. Título y revista coinciden.
- 24 funciones; 2, 3, 5, 10, 20 y 40 parámetros; 10 y 100 evaluaciones por parámetro; Gym de 8 a 264
  parámetros y de 25 a 400 evaluaciones, hasta 3200 en el apéndice; Cobyla, 16 s con dos parámetros.
- «BO-based methods never rank first» en BBOB: la frase está en la fuente.

### `selecciones2026destino`
Fuentes: las tres páginas de la ficha, más las de alcance, ética, indexación, acceso abierto y revisión por pares.
- ISSN, editor, frase literal de no cobro (en dos páginas), 20, 10 y 25 páginas, resumen de 200
  palabras, ocho figuras, tres idiomas, LaTeX, ORCID obligatorio, doble ciego, julio y diciembre,
  Latindex, DOAJ y Dialnet: coinciden.
- Scopus no aparece en las páginas leídas.

### `carabali2021assessing`
Fuentes: Crossref, artículo en la página de PLOS y texto con tablas en Europe PMC.
- Autores, año, título, revista, 15(2) y e0009014: coinciden.
- 11,5, 14,7 y 5,3 %; 21,9, 47,6 y 21,9 % con sus intervalos; factores 2,5, 5,9 y 2,03: coinciden.
- Más notificación en adultos en las tres ciudades: correcto (tabla 3: 3,43, 1,51 y 1,17).
- La duda sobre 2,28 (texto) y 2,38 (tabla 3) está bien señalada. La altitud no se menciona.

### Lista «Está hecho cuando»
- **Claves, fichas y `.bib`:** cumplido. 47, 47 y 47, sin diferencias (script propio, sin guardar).
- **Cada ficha dice qué se verificó:** cumplido en las 47, todas con fecha.
- **Los dos documentos existen y no deciden:** cumplido. Dan opciones a favor y en contra. Todas las
  claves citadas tienen ficha y todas las fichas se citan.
- **Lista «por confirmar» en el reporte:** cumplido, aunque le faltan los puntos de la sección 2.
- Las siete fuentes marcadas (R) coinciden con lo que dice el reporte. `bibliografia/pdfs/` está vacía.

## 2. No coincide

### Gravedad alta

**L1. El DOI de `lopez2019forecasts` no funciona.**
- Esperado: que lleve al artículo.
- Obtenido: doi.org responde «DOI Not Found» y Crossref, 404. Los DOI vecinos (…3.7 y …3.9) sí abren.
- El DOI está bien copiado: PubMed y la revista muestran el mismo. Parece que nunca se registró.
- El `.bib` no trae otro enlace, así que en el manuscrito quedaría uno roto (regla 12 de `AGENTS.md`).
  Enlace que sí abre:
  https://mediccreview.org/dengue-cases-in-colombia-mathematical-forecasts-for-2018-2022/

**L2. El texto completo de López sí se puede leer, y cambia lo que el proyecto sabe.** Está en el enlace
anterior. Responde casi todo lo que la ficha deja «por confirmar»:
- Ecuaciones (imagen de la página): p' = μ(1 − p) − Bpq; q' = Bpq − (μ + θ)q. Son susceptibles e
  infectados **humanos**, en fracciones, sin compartimento de mosquito.
- Tiempo en semanas; μ = 1/3848 por semana; q(1) = 0,1099.
- La «capacidad vectorial» B ocupa el lugar de β.
- Consecuencia: en `docs/ESTADO_DEL_ARTE.md`, la decisión 4 cita solo a Case para βSI y la decisión 6 no
  menciona este antecedente colombiano de modelo solo en humanos.
- **Cuidado con su R₀:** 1099 casos se tomaron como 0,1099 («normalized per 10,000 population»), es
  decir, el 11 % de la población infectada al empezar. Deducción mía: no conviene usar esos R₀ ni como
  orden de magnitud, que es lo que propone la ficha.

### Gravedad media

**R1. Datos de `raponi2024budgets` en el `.bib`.**
- Año: dice 2024; Crossref da febrero de 2025, volumen 29, número 1, páginas 91-101. La ficha los
  dejaba por confirmar, y bastaba consultar Crossref.
- Segundo autor: dice «Rakotonirina Carraz, Nathanael»; Crossref da nombre «Nathanaël Carraz» y
  apellido «Rakotonirina». El texto firma «N. C. Rakotonirina».

**R2. «En funciones sin ruido, la bayesiana nunca queda primera» (`ESTADO_DEL_ARTE.md`) es más amplio
que la fuente.**
- La fuente lo dice solo de BBOB. Las tareas de Gym tampoco tienen ruido, y ahí «BO is the most
  powerful solver for the lowest budget».
- Con 100 evaluaciones por parámetro, AX, BO, LA-MCTS y Optuna se excluyeron por lentos. No perdieron:
  no compitieron. La ficha no lo dice.

**R3. Tiempos de cómputo en la ficha de Raponi.** Dice «más de 20.000 s, sin aclarar con cuántos
parámetros». La fuente lo aclara: «in dimension 10». Con dos parámetros, el caso más cercano a este
proyecto, la tabla I da BO 1087 s, LA-MCTS 389 s, SMAC 5978 s y AX 32 267 s.

**S1. Preprints en Selecciones Matemáticas.** La ficha y `DESTINOS.md` dicen que los acepta, y la página
de envíos lo dice. Pero esa misma página y la de «Acerca de» piden que el material «has not been
published nor sent to other systems of diffusion of any type». Hay que preguntar a la revista.

**C1. «El año con más notificación fue 2016» (ficha de Carabali).** Vale para Cali y Medellín. En
Villavicencio la tabla 3 da 0,81 para 2016 frente a 2014: se notificó menos. El resumen del artículo
también generaliza.

**C2. Falta una diferencia grande en la ficha de Carabali.** En Cali, la probabilidad de notificar dengue
fue 70,1 % en la institución subsidiada y 20,7 % en la contributiva. Pesa para la decisión 8.

**A1. `case2023accurately`: «S(0) es lo que peor se recupera»** (ficha, y decisión 5 de
`ESTADO_DEL_ARTE.md`). Es cierto al variar los valores verdaderos: «S0 appears the most poorly
identified across values of θ∗ by the peak». Pero del ejemplo principal la fuente dice «The infection
rate β is the worst identified». Falta decirlo, porque β es el parámetro central del proyecto.

### Gravedad baja

- **A2.** La duda sobre usar solo I(t) se atribuye a Case. La fuente la atribuye a otros («several
  authors have cautioned»), aunque la comparte.
- **C3.** El artículo trae otra errata que la ficha no señala: escribe «4,760/14,734» para Medellín, que
  daría 32,3 %. El total correcto es 32 437 (tabla 1), y así sí sale 14,7 %.
- **R4.** La ficha deja por confirmar que los programas estén reunidos en Nevergrad. La fuente lo dice:
  «all our experiments are performed with Nevergrad».
- **S2.** La ficha dice que la revista no da plazos. La página de revisión por pares, que no abrió, da 31
  días a los evaluadores.

### Una pista para la duda de Carabali (deducción mía, no lo dice el artículo)

Los factores de dengue se reproducen con las tablas 1 y 2, pero dividiendo cosas distintas según la ciudad:
- Cali: 18 940 / 7574 = 2,50 (casos de los centros de salud).
- Medellín: 27 285 / 4594 = 5,94 (casos del **SIVIGILA**).
- Villavicencio: 1639 / 804 = 2,04 (casos de los centros de salud).

Si es así, los factores no son comparables entre ciudades ni equivalen a 1 dividido por la probabilidad
de notificar. Mientras no se aclare con el apéndice S3, no conviene usarlos.

## 3. No pude comprobar, y por qué

- **Versión final de Raponi:** la página de IEEE llegó vacía. Cotejé el preprint, no la versión publicada.
- **«Nueve programas» en Raponi:** la fuente enumera siete y menciona dos variantes; depende de cómo se cuente.
- **Página de la Royal Society (Case):** respondió 403. Usé PMC y Crossref.
- **Carabali en PMC:** pidió un control antirrobots y no lo pasé. Usé PLOS y Europe PMC.
- **Apéndice S3 de Carabali:** es un PDF y no se descargó.
- **Artículo de López en SciELO:** 403, igual que dice la ficha.
- **Figuras:** no revisé las de ningún artículo. De López solo abrí las imágenes de ecuaciones y valores
  que cito.
- **`AGENTS.md`:** el encargo prohíbe tocarlo, pero tiene un cambio sin commit (la fecha límite de
  resúmenes). La bitácora solo registra la pregunta, no una autorización. No puedo saber quién lo
  cambió ni si hubo permiso.
- **Lo que pasó durante las búsquedas** (permisos negados, un PDF descargado sin querer): no hay
  archivo que lo pruebe.
- **Las otras 42 fuentes:** solo revisé que tengan ficha, entrada y nota de verificación.

No se corrigió nada. Las páginas consultadas se guardaron en la carpeta temporal, fuera del repositorio.
En lo que leí no vi instrucciones dirigidas al agente.
