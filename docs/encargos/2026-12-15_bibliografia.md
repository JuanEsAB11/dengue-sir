# Encargo · Revisión bibliográfica con el subagente bibliógrafo
Fecha: 2026-12-15 · De: JuanEs · Para: el agente (Claude Code)
Guardar como: `docs/encargos/2026-12-15_bibliografia.md`
Sigue al encargo `2026-12-15_armazon_y_readme.md`; valen las mismas reglas.

## Para qué sirve
Saber qué se ha hecho antes de decidir. De este encargo dependen las decisiones abiertas
1, 4, 6, 7, 8 y 10 de la torre (departamento, forma de la ecuación, modelo, altitud,
distribución de los casos y optimización bayesiana), el capítulo de antecedentes del
manuscrito y la elección del destino de publicación.

## Lee primero
1. `AGENTS.md`
2. `docs/TORRE_DE_CONTROL.md`
3. `docs/MODELO.md`
4. `.claude/agents/bibliografo.md`

## Reglas
1. Valen todas las de `AGENTS.md`, en especial la 1 y la 12: ninguna referencia sin abrir.
2. Una pregunta a la vez, con un solo subagente `bibliografo` a la vez.
3. Máximo diez fuentes con ficha por pregunta.
4. Las fichas se escriben en palabras propias. Ningún párrafo copiado de un artículo.
5. No descargues PDF.
6. Si una ruta o un archivo de este encargo no existe, no lo supongas: para y pregunta.

## Preguntas de búsqueda
- P1. Modelos compartimentales (SIR, SEIR, con vector) ajustados a casos de dengue en
  Colombia: qué datos, qué ecuaciones, qué método de estimación.
- P2. Dengue y altitud o temperatura en Colombia y los Andes: cómo cambia la transmisión
  con la altitud y cómo se ha metido eso en un modelo.
- P3. Estimación de parámetros de modelos epidémicos por máxima verosimilitud:
  verosimilitud Poisson y binomial negativa para conteos, fracción de notificación,
  identificabilidad, perfiles de verosimilitud.
- P4. Optimización bayesiana para calibrar modelos epidémicos o de ecuaciones
  diferenciales, frente a optimizadores clásicos y frente a inferencia bayesiana (MCMC).
- P5. Destinos: revistas sin cobro de publicación que reciben modelación epidemiológica o
  estadística aplicada (incluidas revistas colombianas), y requisitos para enviar un
  preprint a arXiv o medRxiv. Para cada destino, anota si el dato se comprobó en la
  página oficial y en qué fecha.
- P6. V Congreso Colombiano de Estadística: página oficial, fechas de envío de resúmenes,
  formato y temática donde encaja el trabajo.

## Pasos
1. Escribe `bibliografia/PLAN.md`: para cada pregunta, palabras clave en español y en
   inglés, y las fuentes donde vas a buscar. **Para aquí** y muéstramelo.
2. Cuando yo escriba «aprobada», lanza `bibliografo` con P1. Al volver, muéstrame su
   reporte y dos fichas al azar. **Para aquí**: sigo yo revisando la calidad.
3. Si apruebo, sigue con P2 a P6, una por una. Después de cada una, agrega una entrada
   RESULTADO a la bitácora con cuántas fichas salieron.
4. Escribe `docs/ESTADO_DEL_ARTE.md`: una tabla con una fila por fuente (clave, año,
   región, modelo, datos, estimación, altitud sí/no, hallazgo en una línea) y, debajo,
   una sección por decisión abierta con lo que dice la literatura a favor de cada opción.
   No decidas: expón.
5. Escribe `docs/DESTINOS.md` con lo encontrado en P5 y P6.

## Qué no puedes tocar
- `AGENTS.md`, `CLAUDE.md`, `.claude/`, `docs/MODELO.md`, `docs/referencia/`, `datos/`.
- Si para avanzar necesitas cambiar algo de esta lista, no lo cambies: escríbelo como
  PREGUNTA en la bitácora y sigue con otra cosa.

## Para y avísame cuando
- Tengas el plan de búsqueda (paso 1).
- Vuelva el primer subagente (paso 2).
- Una búsqueda pida registrarse, pagar o aceptar términos en algún sitio.

## Está hecho cuando
- [ ] Cada clave de `bibliografia/INDICE.md` tiene su ficha en `bibliografia/fichas/` y su
      entrada en `bibliografia/referencias.bib` (compruébalo con un script corto o con grep).
- [ ] Cada ficha dice qué se verificó (resumen, texto completo o solo la página).
- [ ] `docs/ESTADO_DEL_ARTE.md` y `docs/DESTINOS.md` existen y no deciden por mí.
- [ ] La lista «por confirmar» está en el reporte.

## Qué entregas y dónde
- `bibliografia/PLAN.md`, `bibliografia/INDICE.md`, `bibliografia/referencias.bib`,
  `bibliografia/fichas/*.md`, `docs/ESTADO_DEL_ARTE.md`, `docs/DESTINOS.md`.
- Un reporte corto en `docs/encargos/2026-12-15_bibliografia_REPORTE.md` con: qué
  hiciste, cuántas fuentes por pregunta, cuáles quedaron por confirmar y qué espera
  decisión mía.
- La torre actualizada y una entrada nueva en la bitácora.
