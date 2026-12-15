# Plan de búsqueda bibliográfica

Encargo: `docs/encargos/2026-12-15_bibliografia.md` · Escrito: 2026-12-15

**Estado: aprobado** por JuanEs el 2026-12-15 («aprobada»).

## Reglas comunes a las seis preguntas

- Una pregunta a la vez, con un solo subagente `bibliografo`.
- Máximo diez fuentes con ficha por pregunta. Es un tope, no una meta.
- Una fuente entra solo si se abrió su página y se confirmaron autores, año, título y revista. Si
  no abrió, va a la lista «por confirmar» del reporte, sin ficha.
- No se descargan PDF. Si un sitio pide registrarse, pagar o aceptar términos, se para y se avisa.
- Sin límite de año. A igual utilidad, se prefiere lo publicado desde 2010. Los trabajos
  metodológicos clásicos entran aunque sean anteriores.
- Orden de preferencia: artículo con DOI, informe oficial (INS, OPS), preprint, tesis. Un preprint
  o una tesis se marca como tal en la ficha.
- Si una fuente responde a dos preguntas, tiene una sola ficha, y el índice nombra las dos.

## P1. Modelos compartimentales ajustados a casos de dengue en Colombia

- **Español:** modelo SIR dengue Colombia; modelo SEIR dengue Colombia; modelo matemático
  transmisión dengue; ecuaciones diferenciales dengue *Aedes aegypti*; estimación de parámetros
  dengue SIVIGILA; número básico de reproducción dengue Colombia; los mismos términos con Caldas,
  Valle del Cauca, Cali, Antioquia, Medellín, Bello, Tolima, Ibagué, Santander y Huila.
- **Inglés:** dengue compartmental model Colombia; SIR SEIR dengue Colombia parameter estimation;
  SIR-SI vector-host model dengue Colombia; basic reproduction number dengue Colombia; dengue
  model fitting surveillance data Colombia.
- **Dónde:** PubMed, SciELO, Crossref, arXiv, medRxiv; *Biomédica*, *Revista de Salud Pública*,
  *Revista Colombiana de Estadística*; repositorio institucional de la UNAL.
- **Entra si:** usa un modelo de compartimentos y casos de dengue de algún lugar de Colombia. Un
  trabajo solo teórico, sin datos, entra únicamente si hace falta por sus ecuaciones.
- **Qué se anota:** forma de la incidencia (βSI o βSI/N), qué es N, si hay mosquito, qué se compara
  con los casos, condiciones iniciales, unidad de tiempo y método de estimación.
- **Decisiones de la torre que alimenta:** 1, 4 y 6; de paso, 5, 14, 15 y 16.

## P2. Dengue y altitud o temperatura en Colombia y los Andes

- **Español:** dengue altitud Colombia; dengue gradiente altitudinal; *Aedes aegypti* altura sobre
  el nivel del mar Colombia; dengue temperatura Andes; dengue pisos térmicos; dengue clima
  Colombia; dengue altitud Ecuador, Perú, Bolivia.
- **Inglés:** dengue altitude Colombia; dengue elevation gradient Andes; *Aedes aegypti* elevation
  range Colombia; temperature-dependent dengue transmission model; thermal response *Aedes
  aegypti* R0; dengue highland expansion Andes.
- **Dónde:** PubMed, SciELO, Crossref, medRxiv, OPS (IRIS), INS (*Biomédica* e informes de evento).
- **Entra si:** mide la relación entre dengue o su vector y la altitud o temperatura en Colombia o
  los Andes, o propone una forma de poner la temperatura en la transmisión (aquí vale cualquier
  región).
- **Qué se anota:** cortes de altitud usados, rango de altitudes, departamentos, y la función que
  une temperatura y transmisión, si la hay.
- **Decisiones que alimenta:** 1 y 7.

## P3. Máxima verosimilitud en modelos epidémicos

- **Español:** estimación de parámetros máxima verosimilitud modelo epidémico; verosimilitud
  binomial negativa conteos epidemia; identificabilidad modelo SIR; subregistro dengue Colombia.
- **Inglés:** maximum likelihood estimation SIR model; negative binomial likelihood epidemic
  counts; Poisson likelihood ODE epidemic model; practical identifiability SIR reporting rate;
  profile likelihood ordinary differential equations; trajectory matching epidemic; dengue
  underreporting expansion factor.
- **Dónde:** PubMed, Crossref, arXiv (stat.ME, q-bio.PE); páginas de editoriales, para libros.
- **Entra si:** explica o compara la verosimilitud, la fracción notificada o la identificabilidad
  en modelos de ecuaciones diferenciales. No tiene que ser sobre dengue.
- **Qué se anota:** distribución de los casos, qué parámetros no se pueden separar entre sí, cómo
  se calculan los intervalos y qué optimizador se usa.
- **Decisiones que alimenta:** 8; de paso, 5, 14 y 15.

## P4. Optimización bayesiana para calibrar modelos

- **Español:** optimización bayesiana calibración modelo epidémico; optimización bayesiana
  ecuaciones diferenciales; procesos gaussianos calibración modelos.
- **Inglés:** Bayesian optimization epidemic model calibration; Bayesian optimization ODE
  parameter estimation; Gaussian process surrogate likelihood; Bayesian optimization versus
  Nelder-Mead; MCMC versus maximum likelihood epidemic model; multi-start optimization ODE models.
- **Dónde:** arXiv (stat.ML, stat.CO, q-bio.QM), Crossref, PubMed.
- **Entra si:** aplica optimización bayesiana a calibrar un modelo, o la compara con optimizadores
  clásicos o con MCMC (inferencia bayesiana por muestreo).
- **Cuidado:** «optimización bayesiana» (buscar un máximo con pocas evaluaciones) e «inferencia
  bayesiana» (obtener la distribución de los parámetros) son cosas distintas. La ficha dice cuál es.
- **Qué se anota:** costo de cada evaluación del modelo, número de parámetros y con qué se comparó.
- **Decisiones que alimenta:** 10.

## P5. Destinos de publicación sin cobro

- **Español:** revista sin cobro por publicación estadística Colombia; revista acceso abierto
  diamante epidemiología; instrucciones para autores *Revista Colombiana de Estadística*;
  instrucciones para autores *Biomédica*; cargos por publicación.
- **Inglés:** diamond open access epidemiology journal; no article processing charge mathematical
  biology; arXiv submission requirements endorsement; medRxiv submission requirements.
- **Dónde:** la página oficial de cada revista, arXiv y medRxiv. DOAJ y SciELO sirven para
  encontrar candidatas, pero el cobro se comprueba en la página oficial.
- **Entra si:** la página oficial dice que no cobra, o que no cobra en alguna modalidad.
- **Qué se anota:** alcance, cobro, idioma, tipo de artículo, extensión, política sobre preprints,
  y si el dato se comprobó en la página oficial y en qué fecha.
- **Decisiones que alimenta:** 13.

## P6. V Congreso Colombiano de Estadística

- **Español:** V Congreso Colombiano de Estadística 2027; congreso estadística Cali 2027
  Universidad Autónoma de Occidente; envío de resúmenes congreso colombiano de estadística.
- **Inglés:** Colombian Congress of Statistics 2027 Cali.
- **Dónde:** página oficial del congreso, Universidad Autónoma de Occidente y entidades que lo
  organizan. Las redes sociales y las noticias solo sirven como pista.
- **Qué se anota:** fecha límite de resúmenes, formato, modalidades (ponencia o póster), costo de
  inscripción y temática donde encaja el trabajo. Lo que no esté publicado queda «por confirmar».
- **Qué alimenta:** la fecha que falta en «Fechas que mandan» de la torre.
