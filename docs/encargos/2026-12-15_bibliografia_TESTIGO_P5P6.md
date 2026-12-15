# Testigo · Encargo 02, preguntas P5 y P6: dónde publicar y congreso

Fecha: 2026-12-15 · De: subagente `testigo` (no participó en la búsqueda) · Para: JuanEs
Revisado: 10 de 10 fuentes, en el orden que pidió JuanEs, contra el texto crudo de sus páginas oficiales.
Estado: completo.

## Veredicto

**Las diez fuentes existen y sus enlaces son oficiales. Las siete revistas y los dos servidores de preprints no cobran por enviar ni por publicar; el congreso sí cobra la inscripción.** La fecha del congreso está bien: viernes 5 de febrero de 2027. Los errores están en las condiciones, y cuatro cambian decisiones:

1. **medRxiv incluye los datos agregados** en lo que necesita comité de ética. La ficha dice que no habla de ellos.
2. **arXiv pone la investigación de pregrado** entre lo que normalmente no acepta.
3. **medRxiv no sube lo que ya esté en arXiv.** Hay que escoger uno.
4. **La Revista Facultad Nacional de Salud Pública** pide declarar que el texto no irá a internet antes de su decisión.

| Clave | Veredicto | Lo que más pesa |
|-|-|-|
| `cce2027congreso` | Con correcciones | Fechas, sede y costos son exactos. La guía sí se puede leer: resumen de hasta 300 palabras, en Word y en PDF |
| `biomedica2026destino` | Con correcciones | No cobra y no admite preprints: confirmado. Faltan el formato Word, la declaración de inteligencia artificial y la duración (de seis meses a un año) |
| `rce2026destino` | Con correcciones | Sin cobro, español o inglés y preprint permitido: confirmado. La guía para autores existe, pero su enlace en la página está roto |
| `medrxiv2026destino` | Con correcciones (**importantes**) | Los datos agregados **no** quedan exentos del comité de ética. No sube lo que ya esté en otro servidor, como arXiv |
| `arxiv2026destino` | Con correcciones (**importantes**) | Su lista de lo que normalmente no acepta incluye «Undergraduate or high school research» y trabajos de curso. Cobro, aval e inglés: bien |
| `rfnsp2026destino` | Con correcciones (**importantes**) | Pide declarar que el texto no irá a internet antes de la decisión. Sí fija extensión: 4000 palabras. Retirarlo ya aprobado cuesta |
| `integracion2026destino` | Con correcciones | Cobro cero y preprint permitido: confirmado. Pide aprobaciones éticas, «cuando aplique», para análisis de grupos. Publindex la clasificó solo hasta 2020 |
| `rpsp2026destino` | Con correcciones | Cobro cero, idiomas y extensión: confirmado. Faltan el tope de 35 referencias, la aplicación fuera del lugar de origen y una regla fuerte sobre inteligencia artificial |
| `sort2026destino` | Se puede creer, con añadidos | Cobro cero confirmado. Los preprints se permiten sin límite de momento. Las 25 páginas son orientativas |
| `biomath2026destino` | Se puede creer, con añadidos | Cobro cero y preprint recomendado: confirmado. Nombra la epidemiología y las herramientas computacionales |

## 1. Comprobado, y cómo

Cada página se bajó con `curl` a la carpeta temporal y se leyó su texto completo, no un resumen. Los enlaces del `.bib` son los de las fichas y abren.

### `cce2027congreso`

- Las ocho páginas abren y son de la Sociedad Colombiana de Estadística. **Es la edición correcta:** el título dice «III Congreso», pero el texto anuncia «el V Congreso Colombiano de Estadística, que se llevará a cabo del 31 de mayo al 4 de junio de 2027», con pie de 2026.
- **Fechas:** resumen, «Viernes 5 de febrero de 2027»; aceptación, 22 de febrero; inscripción de ponentes, 15 de marzo; artículo en extenso, 22 de marzo; inscripción ordinaria, 5 de abril; extraordinaria, 3 de mayo. Los días de la semana corresponden al calendario. La fecha de `AGENTS.md` coincide.
- **Costos:** las doce cifras en pesos coinciden. La página da también dólares (estudiantes: 91, 105 y 119).
- Edición de 2025: fechas, sede y tarifas de estudiante coinciden con sus páginas.
- Sede, nueve temáticas, modalidades, memorias, comité y «Próximamente» en Programación: coinciden.
- **Duda resuelta, la guía para autores:** se leyó como texto desde el enlace público de la página. Dice: «El texto del resumen no debe exceder las 300 palabras y debe escribirse en letra Times New Roman, tamaño 12, con interlineado sencillo» y «el resumen debe enviarse tanto en formato PDF como en formato Word». Pide título en español y en inglés, autores, afiliación y palabras clave.
- Rareza de la fuente: el encabezado de la guía dice «XXVIII Simposio Internacional de Estadística 2018», pero sus palabras clave dicen «V Congreso Colombiano de Estadística». Parece un resto de otra plantilla (deducción mía).

### `biomedica2026destino`

- Los dos enlaces abren y son de la revista del INS. ISSN, periodicidad, idiomas, tipos de artículo, título de 165 caracteres, resumen de 250 palabras, ocho evaluadores, ORCID, Google Académico y carta firmada: coinciden.
- **Cobro cero, dos veces:** «no cobra ninguna tarifa a los autores por concepto de procesamiento de artículos (APC) ni tampoco por el envío de manuscritos», y en preguntas frecuentes, «La publicación en la revista no tiene costo».
- **No admite preprints, literal:** «Las contribuciones deben ser completamente inéditas y no deben estar sujetas a publicación simultánea en otras revistas ni haber sido previamente publicadas en portales de internet. En virtud de esta política, no se admitirán manuscritos que hayan aparecido previamente como preprints».
- **Avisos hasta el 2026-12-01:** ninguno cierra los envíos ni pone tarifas. El plazo del 15 de febrero de 2027 es solo para un suplemento de resistencia antimicrobiana. «La revista recibe artículos para publicación durante todo el año».

### `rce2026destino`

- Los cuatro enlaces abren y son del portal de la UNAL. ISSN, idiomas, periodicidad, 20 semanas, dos evaluadores y un tercero, doble ciego, Turnitin e indexación: coinciden.
- **Cobro cero, literal:** «This journal does not levy any charges to authors for submission, processing, or publication».
- **Preprint:** «Authors are permitted and encouraged to post their work online (e.g., in institutional repositories or on their website) prior to and during the submission process». No nombra arXiv.
- **Encaje:** la sección aplicada cita la medicina entre sus campos y pide datos reales.
- **Avisos:** los más recientes son de 2023 y 2019. Ninguno anuncia cierres ni tarifas. Último número: volumen 49, número 2, del 2026-07-16.

### `medrxiv2026destino`

- Los tres enlaces abren y son oficiales. Cobro («There is no fee to submit manuscripts to medRxiv»), inglés obligatorio, de 2 a 4 días, licencias, retiro, financiación, intereses (36 meses), datos e inteligencia artificial: coinciden.
- **Admite este tipo de trabajo:** «medRxiv welcomes computational/mathematical papers that model disease prevalence and transmission, for example». Deben ser artículos completos; no bastan «straightforward correlations or extrapolations» de datos públicos.
- **No admite** «Theses/undergraduate dissertations, term papers». No pide título ni aval.
- El registro previo solo se exige a ensayos y otros estudios con intervención. No aplica aquí.
- La contradicción sobre revisiones sistemáticas que anota la ficha es real.

### `arxiv2026destino`

- Los ocho enlaces abren y son oficiales. Cobro, licencias, categorías, afiliación, permanencia y los dos caminos del aval: coinciden.
- **Aval:** desde el 21 de enero de 2026 el correo institucional no basta. Hace falta además un trabajo propio ya aceptado en el mismo dominio, o el aval personal de un autor establecido. La página confirma que «arXiv staff are not able to personally endorse arXiv authors».
- **Inglés:** la exigencia está en https://info.arxiv.org/help/faq/multilang.html: «require that all submissions have an English version of the paper». No basta traducir el resumen.
- **Inteligencia artificial:** pide «to report in their work any significant use of sophisticated tools», incluida la generativa de texto. No puede figurar como autora, y cada autor responde por todo el contenido.
- **Duda resuelta, fecha del inglés:** la entrada del 13 de enero de 2026 sí abrió. La regla rige desde febrero de 2026 (nota editada el 11 de febrero). La versión en inglés va primero.
- **Límite de envíos:** dos por mes, regla del 1 de octubre de 2026. También cuentan los rechazados.

### `rfnsp2026destino`

- Los seis enlaces abren y son oficiales. Cobro, traducción al inglés, tipos de artículo, depósito de datos, carta del comité, autoría e indexación: coinciden.
- **Cobro cero, literal:** «La revista no cobra valor alguno a los autores por el sometimiento, edición ni publicación del manuscrito».
- **La traducción es un gasto real:** la revista «sólo puede asumir los costos de la corrección de los textos en español y la traducción del resumen al portugues».
- «Modelado matemático y simulación» existe como categoría del sitio.
- **Duda resuelta, extensión:** está en la plantilla oficial de investigación, leída como texto: «debe tener máximo 4000 palabras», de la introducción hasta antes de las referencias; seis figuras, tablas o imágenes; resumen de 250 palabras; título de 15.

### `integracion2026destino`

- Los dos enlaces abren y son del portal de la UIS. ISSN, idiomas, periodicidad, de 4 a 6 meses, Turnitin, COPE, código y plantilla TeX: coinciden.
- **Cobro cero, literal:** «La revista no cobra costos por envío ni por procesamiento de artículos».
- **Preprint, literal:** no acepta lo ya publicado, «excepto en la forma de un resumen o como parte de una investigación publicada o tesis académica o como una pre-impresión electrónica». Por eso el resumen del congreso tampoco estorba.
- **Alcance:** «en todas las áreas de las matemáticas», teórico o aplicado. Recibe artículos todo el año, sin avisos de cierre.

### `rpsp2026destino`

- Los dos enlaces abren y son de la OPS. ISSN, idiomas, 3500, 2500 y 800 palabras, resumen de 250, tres evaluadores, datos, ética e indexación: coinciden.
- **Cobro cero, literal:** «Publication in the journal has no cost for authors», con acceso abierto diamante.
- **Preprint:** la ficha lo cuenta bien. «Any instance of possible prior publication in any form, including pre-prints [...] must be disclosed», con copia o enlace. No dice que los acepte.
- **Exención ética:** «For exempt studies: Provide documentation of the exemption from relevant committees».
- Su alcance nombra «research methodology» y la prevención de enfermedades. No vi avisos de cierre en la portada.

### `sort2026destino`

- Los cuatro enlaces abren y son de Idescat. ISSN, siete universidades, inglés, resumen de 75 a 100 palabras, un solo PDF, plantilla, financiación, género, periodicidad e indexación: coinciden.
- **Cobro cero, literal:** «SORT does not apply any fee either for manuscript submission or article publication».
- **Duda resuelta, preprints:** la página de autoarchivo no pone momento: «The journal allows the deposit and dissemination of article preprints». Nombra arXiv como ejemplo.
- **Encaje:** «Articles should be preferably of an applied nature and may include computational or educational elements».
- **Aviso:** la plataforma de envíos RACO estaría cerrada «from December 7th to December 13th». No dice el año; si es 2026, ya pasó.

### `biomath2026destino`

- Los dos enlaces abren y son de la Academia de Ciencias de Bulgaria. ISSN, editor, 20 semanas, 23 % y 36 %, dos evaluadores, formato, apéndice de datos e indexación: coinciden.
- **Cobro cero, literal:** «No fees are charged to authors for article submission or processing». Solo se paga el envío postal si se quiere el ejemplar impreso.
- **Preprint:** lo pide «prior to submission» y nombra arXiv, bioRxiv, medRxiv y Zenodo.
- **Duda resuelta, ética:** la página abrió. Sigue a COPE y pide conservar los datos y el acceso a ellos. No menciona comité de ética ni inteligencia artificial. https://biomath.math.bas.bg/biomath/index.php/biomath/publicationEthics
- El número actual (volumen 15, número 2, 2026) trae varios modelos epidémicos.


## 2. No coincide

Cada corrección va en una línea. La gravedad alta cambia una decisión; la media puede costar tiempo, dinero o un plazo; la baja es de precisión.

### `cce2027congreso`

**Media. C1. El formato del resumen no está «por confirmar»: está en la guía.** Fuente: https://docs.google.com/document/d/1Bt7iLmu4L2zqSwMA2u3gIhnaAb2gU_wb/edit
- `bibliografia/fichas/cce2027congreso.md`. Donde dice «- Extensión, formato e idioma: por confirmar; las páginas leídas no los dicen.», poner «- Según la guía: hasta 300 palabras, Times New Roman 12, interlineado sencillo; título en español y en inglés, autores, afiliación y palabras clave. Se envía en Word **y** en PDF. La plantilla trae «Resumen» y «Abstract», pero no dice de forma expresa si el texto va en los dos idiomas: por confirmar.».
- `bibliografia/fichas/cce2027congreso.md`. Donde dice «leídas con una herramienta que resume la página. **No se pudo», poner «leídas con una herramienta que resume la página. El testigo leyó».
- `bibliografia/fichas/cce2027congreso.md`. Donde dice «leer** la guía para autores: el enlace abrió, pero solo mostró el título «Plantilla - Resumen - SCE».», poner «después el texto de la guía para autores. Su encabezado conserva el nombre de un simposio de 2018.».
- `docs/DESTINOS.md`. Donde dice «- **Guía para autores**, que no se pudo leer:», poner «- **Guía para autores:** resumen de hasta 300 palabras, título en español y en inglés, autores, afiliación y palabras clave; Times New Roman 12; se envía en Word y en PDF:».
- `docs/DESTINOS.md`. Donde dice «extensión, formato e idioma del resumen; hora de cierre;», poner «si el texto del resumen va también en inglés; hora de cierre;».

**Media. C2. Quien presenta no puede esperar a las tarifas de abril o mayo.** Su inscripción cierra el 15 de marzo, el mismo día que el pronto pago (deducción mía al cruzar las dos páginas). Tiene tres semanas para pagar desde la aceptación.
- `docs/DESTINOS.md`. Donde dice «320.000 pesos hasta el 15 de marzo, 370.000 hasta el 5 de abril y», poner «320.000 pesos hasta el 15 de marzo, que es también el último día para inscribirse si se presenta. Para asistentes, 370.000 hasta el 5 de abril y».

### `biomedica2026destino`

**Media. B1. El manuscrito va en Word.** «el manuscrito se debe enviar en Word». La ficha no lo dice, y un texto escrito en LaTeX habría que convertirlo. Fuente: https://revistabiomedica.org/index.php/biomedica/about/submissions
- `bibliografia/fichas/biomedica2026destino.md`. Donde dice «- **Idiomas:** español e inglés.», poner «- **Idiomas:** español e inglés. Título, resumen y palabras clave van en los dos. **Formato:** Word, Arial 12, a doble espacio.».

**Media. B2. Sí da un tiempo total.** «El proceso puede tardar de seis meses a un año». Fuente: https://revistabiomedica.org/index.php/biomedica/faq
- `bibliografia/fichas/biomedica2026destino.md`. Donde dice «- **Revisión:** no da un tiempo total. El autor tiene dos semanas para responder a los comentarios.», poner «- **Revisión:** «de seis meses a un año» (preguntas frecuentes). El autor tiene dos semanas para responder a los comentarios; si pasan otras cuatro sin respuesta, retiran el manuscrito.».

**Media. B3. La revisión del inglés la consiguen los autores.** «los autores deben hacer revisar la calidad del inglés del manuscrito o del resumen, por parte de un experto en el idioma, y enviar la certificación». No da precio. Que la paguen ellos es deducción mía.
- `bibliografia/fichas/biomedica2026destino.md`. Donde dice «tras la aceptación pide una certificación de la revisión del inglés. Las», poner «tras la aceptación, los autores deben hacer revisar el inglés «del manuscrito o del resumen» por un experto y enviar la certificación en menos de dos semanas. Las».
- `bibliografia/fichas/biomedica2026destino.md`. Donde dice «páginas leídas no dicen quién la paga.», poner «páginas leídas no dan un precio; queda a cargo de los autores.».
- `bibliografia/fichas/biomedica2026destino.md`. Donde dice «- Quién paga la revisión del inglés: por confirmar.», poner «- Si con el texto en español basta certificar el inglés del resumen: por confirmar.».
- `docs/DESTINOS.md`. Donde dice «Pide certificar la revisión del inglés y no dice quién la paga; ocho evaluadores propuestos», poner «Manuscrito en Word. Los autores consiguen la certificación del inglés. Ocho evaluadores propuestos. De seis meses a un año de proceso».

**Media. B4. La declaración de inteligencia artificial es más exigente.** Va en la carta y en el manuscrito, y debe dar «el nombre de la herramienta utilizada, las secciones del manuscrito en las que fue empleada, así como el propósito y la forma de uso». Este proyecto la necesitaría.
- `bibliografia/fichas/biomedica2026destino.md`. Donde dice «- La inteligencia artificial se declara y no puede figurar como autora.», poner «- La inteligencia artificial no puede figurar como autora. Su uso se declara en la carta y en un párrafo antes de las referencias: herramienta, secciones, propósito y forma de uso; si sirvió para analizar datos, también en los métodos.».

**Baja. B5. La autorización ética se pide para experimentar.** «para la experimentación en humanos o animales».
- `bibliografia/fichas/biomedica2026destino.md`. Donde dice «métodos. No dice qué hacer con datos secundarios o agregados.», poner «métodos; la pide «para la experimentación en humanos o animales». No dice qué hacer con datos secundarios o agregados.».

**Baja. B6. Falta la cesión de derechos.** Tras la aceptación, todos los autores firman la cesión de los derechos de reproducción.
- `bibliografia/fichas/biomedica2026destino.md`. Donde dice «y tiene ORCID y perfil de Google Académico.», poner «y tiene ORCID y perfil de Google Académico. Tras la aceptación, todos firman la cesión de los derechos de reproducción.».

### `rce2026destino`

**Media. R1. La guía para autores es un PDF y el enlace de la revista falla.** El de la página, https://revistas.unal.edu.co/public/journals/28/public/InformationAuthors, da error 404. Con «.pdf» al final responde. No lo descargué, por regla: JuanEs debe abrirlo, porque ahí pueden estar la extensión y otros requisitos.
- `bibliografia/fichas/rce2026destino.md`. Donde dice «está en un enlace aparte y podría ser un PDF.», poner «está en un PDF: https://revistas.unal.edu.co/public/journals/28/public/InformationAuthors.pdf (el enlace que da la página, sin «.pdf», está roto).».

**Media. R2. Falta la exclusividad.** Los trabajos «have not been previously published and are not being given simultaneously for publication elsewhere». Importa por el artículo en extenso del congreso. Fuente: https://revistas.unal.edu.co/index.php/estad/about
- `bibliografia/fichas/rce2026destino.md`. Donde dice «Título o grado: no lo dicen las páginas leídas.», poner «Título o grado: no lo dicen las páginas leídas. El trabajo no puede estar publicado antes ni enviado a la vez a otra revista; si el artículo en extenso de un congreso cuenta, por confirmar.».

**Baja. R3. La novedad que pide es más amplia.** También vale «applying it for the first time in a field».
- `docs/DESTINOS.md`. Donde dice «Pide algo nuevo en estadística. 20 semanas de revisión en promedio», poner «Pide novedad: un método nuevo, adaptado o aplicado por primera vez en un campo. 20 semanas de revisión en promedio».

### `medrxiv2026destino`

**Alta. M1. La página sí habla de los datos agregados, y los incluye.** La ficha dice «La página no habla de este caso». Texto literal: «for all cases in which human subjects, samples or data were used for research purposes, unless the data are already openly available. This includes research that uses anonymized or aggregated data». Agregar los casos no exime; solo exime que ya sean de acceso abierto. Fuente: https://www.medrxiv.org/about/FAQ
- `bibliografia/fichas/medrxiv2026destino.md`. Donde dice «de personas, salvo que los datos ya estén disponibles públicamente. No acepta como aval el resultado», poner «de personas, salvo que ya sean de acceso abierto. **Incluye los datos anonimizados o agregados** y los de acceso controlado. No acepta como aval el resultado».
- `bibliografia/fichas/medrxiv2026destino.md`. Donde dice «comité: por confirmar. La página no habla de este caso.», poner «comité: por confirmar. Agregarlos no basta: la página incluye «anonymized or aggregated data» y solo exime los datos «already openly available».».
- `docs/DESTINOS.md`. Donde dice «declaración de un comité, salvo datos ya públicos. Si aplica a los agregados del SIVIGILA: por confirmar», poner «declaración de un comité, **también con datos agregados o anonimizados**, salvo que ya sean de acceso abierto. Si los del SIVIGILA cuentan como abiertos: por confirmar».

**Alta. M2. arXiv y medRxiv no se pueden usar los dos.** «Manuscripts already present on other preprint servers will not be posted». Ni la ficha ni `DESTINOS.md` lo dicen. Fuente: https://www.medrxiv.org/about/FAQ
- `bibliografia/fichas/medrxiv2026destino.md`. Donde dice «- Se puede enviar en cualquier momento antes de que una revista lo publique.», poner «- Se envía antes de que una revista lo acepte: la página de envío excluye lo ya aceptado, aunque las preguntas frecuentes hablan de «publicado». **No sube lo que ya esté en otro servidor de preprints**, como arXiv.».
- `docs/DESTINOS.md`. Donde dice «un análisis simple de datos públicos no suele bastar |», poner «un análisis simple de datos públicos no suele bastar. **No sube lo que ya esté en arXiv: hay que escoger uno** |».

**Baja. M3. La indexación está mal resumida.** La página nombra Google Scholar, Crossref, Semantic Scholar, Europe PubMed Central y Preprint Citation Index. PubMed es lo que se limita a los NIH.
- `bibliografia/fichas/medrxiv2026destino.md`. Donde dice «- **Indexación:** las preguntas frecuentes solo hablan de PubMed para estudios financiados por los NIH.», poner «- **Indexación:** Google Scholar, Crossref, Semantic Scholar, Europe PubMed Central y Preprint Citation Index. PubMed, solo si el estudio lo financian los NIH.».

**Baja. M4. LaTeX se convierte a PDF antes de enviar.**
- `bibliografia/fichas/medrxiv2026destino.md`. Donde dice «- **Extensión:** no lo dicen las páginas leídas.», poner «- **Extensión:** no lo dicen las páginas leídas. **Formato:** PDF o Word; lo escrito en LaTeX se convierte antes a PDF.».

### `arxiv2026destino`

**Alta. A1. La investigación de pregrado está entre lo que normalmente no se acepta.** La ficha dice «No hay reglas propias para estudiantes». La página titula una lista «Content types that are typically NOT accepted include» y pone ahí «Course projects», «Posters» y «Undergraduate or high school research». Más abajo: «Undergraduate or Master's level researchers should consult their advisor before submitting to arXiv». No es una prohibición absoluta, pero este proyecto nace de un curso. Fuente, no citada en la ficha: https://info.arxiv.org/help/policies/content-types.html
- `bibliografia/fichas/arxiv2026destino.md`. Donde dice «- No hay reglas propias para estudiantes ni se exige un título. La afiliación declarada debe ser real.», poner «- No se exige un título, pero la página de tipos de contenido pone entre lo que **normalmente no se acepta** los trabajos de curso, los pósteres y la investigación de pregrado, y pide consultar al director antes de enviar (https://info.arxiv.org/help/policies/content-types.html). La afiliación declarada debe ser real.».
- `docs/DESTINOS.md`. Donde dice «| puede rechazar trabajos de curso |», poner «| **normalmente no acepta investigación de pregrado**, trabajos de curso ni pósteres |».

**Media. A2. Si el texto está en LaTeX, se envía la fuente y no el PDF.** «a PDF file created from a TeX/LaTeX file will typically be rejected». Fuente: https://info.arxiv.org/help/submit_pdf.html
- `bibliografia/fichas/arxiv2026destino.md`. Donde dice «- **Formato:** de preferencia TeX o LaTeX; también PDF y HTML. No acepta documentos escaneados.», poner «- **Formato:** de preferencia TeX o LaTeX; también PDF y HTML. Si se escribió en LaTeX hay que enviar la fuente: el PDF hecho con LaTeX normalmente se rechaza. No acepta documentos escaneados.».

**Baja. A3. Cumplir el primer camino no garantiza el aval.** «some accounts with institutional email and claimed papers will still require personal endorsement». Fuente: https://info.arxiv.org/help/endorsement.html
- `bibliografia/fichas/arxiv2026destino.md`. Donde dice «mismo dominio.», poner «mismo dominio. Aun así, algunas cuentas necesitan el aval personal.».

**Baja. A4. La duda del idioma ya tiene respuesta.**
- `bibliografia/fichas/arxiv2026destino.md`. Donde dice «- La fecha desde la que rige la exigencia de inglés: la página de ayuda no la da; enlaza a una entrada», poner «- Resuelta: la exigencia de inglés rige desde febrero de 2026, y la versión en inglés va primero. Lo dice la entrada».
- `bibliografia/fichas/arxiv2026destino.md`. Donde dice «del blog cuya dirección lleva la fecha 2026/01/13, que no se pudo abrir.», poner «del blog del 13 de enero de 2026: https://blog.arxiv.org/2026/01/13/non-english-paper-submission-guidelines/».

### `rfnsp2026destino`

**Alta. F1. Subir un preprint durante el proceso incumple la declaración que se firma.** La ficha citó solo media frase. Sigue así: «ni se presentará a ningún medio impreso o digital incluyendo internet, antes de conocer la decisión editorial». No nombra los preprints; que uno anterior también choque con «no ha sido publicado previamente en formato impreso o electrónico» es deducción mía. Fuente: https://revistas.udea.edu.co/index.php/fnsp/normaseticas
- `bibliografia/fichas/rfnsp2026destino.md`. Donde dice «formato impreso o electrónico", sin aclarar si un preprint cuenta.», poner «formato impreso o electrónico" y que no se presente "a ningún medio impreso o digital incluyendo internet, antes de conocer la decisión editorial". No nombra los preprints, pero subir uno durante el proceso iría contra esa declaración.».
- `docs/DESTINOS.md`. Donde dice «| no lo dice | Incluye «Modelado matemático», poner «| no los nombra, pero pide no ponerlo en internet antes de la decisión: preguntar | Incluye «Modelado matemático».

**Media. F2. Retirar un artículo ya aprobado cuesta.** «Los autores no podrán retirar el manuscrito cuando este haya sido aprobado para publicación. En caso contrario deberán asumir los costos del proceso». No da el monto. Fuente: https://revistas.udea.edu.co/index.php/fnsp/politicaseditoriales
- `bibliografia/fichas/rfnsp2026destino.md`. Donde dice «autores se encargan de la traducción al inglés.», poner «autores se encargan de la traducción al inglés. Si retiran el manuscrito ya aprobado, asumen los costos del proceso; no dice cuánto.».

**Media. F3. La extensión sí está publicada.** Fuente: https://docs.google.com/document/d/1ULKeVzcKAUMP1CWGPk5C8uwuWd6EzJXk/edit
- `bibliografia/fichas/rfnsp2026destino.md`. Donde dice «- **Extensión:** no lo dicen las páginas leídas.», poner «- **Extensión (plantilla oficial):** hasta 4000 palabras sin contar las referencias, seis figuras o tablas, resumen de 250 palabras y título de 15. Al menos la mitad de las referencias, de los últimos cinco años. **Formato:** Word, sin nombres de autores.».
- `bibliografia/fichas/rfnsp2026destino.md`. Donde dice «- Extensión máxima: por confirmar.», poner «- Extensión máxima: resuelta, 4000 palabras según la plantilla oficial.».

**Media. F4. Aviso reciente: lo que llegue ahora espera a 2027.** Del 11 de diciembre de 2026: los manuscritos recibidos desde ese día «iniciarán su proceso editorial al comienzo de las actividades del próximo año (2027)». Fuente: https://revistas.udea.edu.co/index.php/fnsp/announcement
- `bibliografia/fichas/rfnsp2026destino.md`. Donde dice «- **Revisión:** por pares y ciega; no da plazos.», poner «- **Revisión:** por pares y triple ciega; no da plazos. Lo recibido desde el 11 de diciembre de 2026 empieza su proceso en 2027.».

**Media. F5. Faltan la carta firmada y la inteligencia artificial.** Todos los autores firman la carta de sometimiento, y el uso de inteligencia artificial se describe en la carta y en el texto.
- `bibliografia/fichas/rfnsp2026destino.md`. Donde dice «- Autoría según los cuatro criterios del ICMJE.», poner «- Autoría según los cuatro criterios del ICMJE, con carta de sometimiento firmada por todos. El uso de inteligencia artificial se describe en la carta y en el texto.».

**Baja. F6. Las páginas no coinciden en el idioma.** «Acerca de» dice «Español o inglés»; «Políticas editoriales» añade el portugués. No afecta a este proyecto y no hace falta corregir nada.

### `integracion2026destino`

**Media. I1. La condición ética alcanza a este proyecto más de lo que dice la ficha.** Incluye «análisis estadísticos basados en información de individuos o grupos»; los autores declaran que tienen las aprobaciones «cuando aplique». Fuente: https://revistas.uis.edu.co/index.php/revistaintegracion/about/submissions
- `bibliografia/fichas/integracion2026destino.md`. Donde dice «- Si hay personas o información sensible, pide aprobaciones éticas, consentimientos y autorizaciones.», poner «- Si hay personas, información sensible o «análisis estadísticos basados en información de individuos o grupos», los autores declaran que tienen las aprobaciones éticas y autorizaciones, «cuando aplique». No dice si aplica a casos agregados.».
- `docs/DESTINOS.md`. Donde dice «casos agregados necesita carta de un comité de ética.», poner «casos agregados necesita carta de un comité de ética. Integración pide las aprobaciones, «cuando aplique», para análisis de «individuos o grupos»; la OPS pide el documento de exención si el estudio está exento.».

**Media. I2. La clasificación en Publindex no está vigente según la página.** «clasificada hasta 2020». Fuente: https://revistas.uis.edu.co/index.php/revistaintegracion/about
- `bibliografia/fichas/integracion2026destino.md`. Donde dice «- **Indexación:** Publindex, Redalyc, SciELO,», poner «- **Indexación:** Publindex («clasificada hasta 2020»), Redalyc, SciELO,».

**Baja. I3. El resumen y la tesis también son excepciones.**
- `bibliografia/fichas/integracion2026destino.md`. Donde dice «pre-impresión electrónica".», poner «pre-impresión electrónica". También exceptúa los resúmenes y las tesis.».

### `rpsp2026destino`

**Media. P1. La regla sobre inteligencia artificial puede costar el artículo.** Pide en los métodos cómo y cuánto se usó, con nombres y versiones, y una declaración al final. Incumplirla puede llevar a «rejection prior to publication or retraction after publication». Fuente: https://journal.paho.org/en/instructions-authors
- `bibliografia/fichas/rpsp2026destino.md`. Donde dice «- **Inteligencia artificial:** se declara todo uso mayor que una corrección ligera.», poner «- **Inteligencia artificial:** se declara todo uso mayor que una corrección ligera: en los métodos, cómo se usó, con nombres y versiones; al final, una declaración de uso. Incumplirlo puede llevar al rechazo o a la retractación.».

**Media. P2. Faltan topes y formato.** Hasta 35 referencias y 5 tablas o figuras; documento de Word sin nombres («please don’t upload PDFs»); título de 15 palabras.
- `bibliografia/fichas/rpsp2026destino.md`. Donde dice «- **Investigación original:** hasta 3 500 palabras, sin contar resumen, tablas, figuras ni referencias.», poner «- **Investigación original:** hasta 3 500 palabras, sin contar resumen, tablas, figuras ni referencias; hasta 35 referencias y 5 tablas o figuras. En Word, sin nombres de autores.».

**Media. P3. Pide que sirva fuera del lugar de origen.** Es criterio de selección: «Applicability beyond its place of origin and across the Region of the Americas». Un estudio de un solo departamento tendría que justificarlo (deducción mía).
- `docs/DESTINOS.md`. Donde dice «Hasta 3500 palabras; pesa más el mensaje de salud que el método», poner «Hasta 3500 palabras y 35 referencias, en Word. Debe servir más allá del lugar de origen; pesa más el mensaje de salud que el método».

### `sort2026destino`

**Baja. S1. Las 25 páginas no son un máximo.** «should not normally exceed about 25 pages [...] (40 pages of the format provided by the SORT LaTeX template)», y acepta más si el tema lo justifica. Fuente: https://www.idescat.cat/sort/normes.html
- `docs/DESTINOS.md`. Donde dice «Unas 25 páginas como máximo», poner «Normalmente hasta unas 25 páginas, o 40 con su plantilla».

**Baja. S2. El permiso para preprints es más amplio.** Fuente: https://www.idescat.cat/sort/selfarchiving.html
- `bibliografia/fichas/sort2026destino.md`. Donde dice «- La frase habla de preprints «durante el proceso de envío»; si uno anterior al envío se trata igual:», poner «- Resuelta: la página de autoarchivo permite «the deposit and dissemination of article preprints» sin».
- `bibliografia/fichas/sort2026destino.md`. Donde dice «por confirmar.», poner «limitarlo a un momento.».
- `docs/DESTINOS.md`. Donde dice «sí, durante el envío», poner «sí».

**Baja. S3. Los autores ceden los derechos de explotación** y el artículo no puede estar a la vez en otra revista. Fuente: https://www.idescat.cat/sort/publishing.html
- `bibliografia/fichas/sort2026destino.md`. Donde dice «Registrarse en la plataforma RACO para enviar.», poner «Registrarse en la plataforma RACO para enviar. No puede estar a la vez en otra revista, y los autores ceden los derechos de explotación.».

### `biomath2026destino`

**Media. H1. El tema encaja mejor de lo que dice la ficha, y la exigencia también es más clara.** Acoge trabajos con «mathematical and computational tools» en «epidemiology, medicine». A la vez, los resultados «should include deeper and substantial involvement of mathematical theory and non-routine mathematical methodologies», o ser aplicaciones nuevas de técnicas conocidas. Fuente: https://biomath.math.bas.bg/biomath/index.php/biomath/about
- `bibliografia/fichas/biomath2026destino.md`. Donde dice «- Un modelo SIR cae en el tema general. La revista pide resultados matemáticos: un trabajo sobre todo», poner «- Un modelo SIR cae en el tema: nombra la epidemiología y las herramientas computacionales. Pide teoría matemática de peso o una aplicación nueva de técnicas conocidas: un trabajo sobre todo».
- `docs/DESTINOS.md`. Donde dice «Pide resultados matemáticos; aceptó el 23 % en 2025», poner «Nombra la epidemiología, pero pide teoría matemática de peso o una aplicación nueva de técnicas conocidas; aceptó el 23 % en 2025».

**Baja. H2. La política de ética ya se leyó.**
- `bibliografia/fichas/biomath2026destino.md`. Donde dice «- Idioma, extensión y política de ética: por confirmar.», poner «- Idioma y extensión: por confirmar. La política de ética sigue a COPE y no menciona comité de ética.».


## 3. No pude comprobar, y por qué

### `cce2027congreso`

- Hora de cierre del 5 de febrero, si un estudiante de pregrado puede presentar, duración de la ponencia y tamaño del póster: ninguna página lo dice.
- Los formularios de envío e inscripción no se abrieron, por regla. Podrían pedir datos que las páginas no anuncian.

### `biomedica2026destino`

- Si el resumen o el artículo en las memorias del congreso cuenta como publicación previa. La regla de «portales de internet» apunta a que el artículo en extenso sería un problema (deducción mía). Hay que preguntarlo.
- Si un estudio con casos agregados necesita comité de ética: la página no lo dice.
- Los formatos de carta de remisión son archivos para descargar y no se abrieron.

### `rce2026destino`

- Extensión máxima, comité de ética, datos, código e inteligencia artificial: no están en las páginas. Pueden estar en la guía en PDF, que no se abrió.
- Cómo tratan en Turnitin la coincidencia con un preprint propio. La portada dice que rechazan de inmediato el autoplagio.

### `medrxiv2026destino`

- Si los datos del SIVIGILA cuentan como «already openly available». Lo decide medRxiv al revisar. Conviene tener antes un concepto del comité de la universidad (consejo mío, no de la página).
- El formulario de envío pide registrarse y no se abrió.

### `arxiv2026destino`

- Cuántos trabajos debe tener quien avala en q-bio o stat: la página dice que depende del área y no da el número.
- Si un trabajo de pregrado bueno y con aval pasaría la moderación: «typically» deja margen y deciden los moderadores.
- El formulario de envío pide cuenta y no se abrió.

### `rfnsp2026destino`

- Si un estudio con casos agregados necesita carta del comité. Pide la aprobación de «la investigación con seres humanos o animales» y no habla de datos agregados.
- El monto de los «costos del proceso» y el precio de una traducción.
- La carta de sometimiento, la lista de chequeo y la guía de envío son archivos aparte y no se abrieron.

### `integracion2026destino`

- Extensión máxima: las normas editoriales son un PDF que no se abrió: https://revistas.uis.edu.co/public/journals/6/docs/Integracion_NormasEditoriales_esES.pdf
- Si recibe trabajos centrados en datos de salud, y su política de inteligencia artificial: las páginas no lo dicen.

### `rpsp2026destino`

- Si declarar un preprint basta para que lo acepten, y si los casos agregados cuentan como investigación con personas: la página no lo dice.
- El formulario de autoría es un PDF y no se abrió.

### `sort2026destino`

- La plataforma RACO respondió con un control antirrobots (error 403). No lo pasé, por regla, así que no sé si ya reabrió.
- La declaración de ética completa está en otro repositorio y no se abrió. Las páginas leídas no hablan de inteligencia artificial ni de comité de ética.

### `biomath2026destino`

- Idioma y extensión: ninguna página los fija. Los títulos del número actual están en inglés.
- Si aceptaría un trabajo centrado en datos: hay que preguntar a la revista.

## Cómo se comprobaron las correcciones

Un script buscó cada «texto viejo» en su archivo: todos existen tal cual y una sola vez. No edité fichas, `.bib`, índice, `DESTINOS.md`, `AGENTS.md` ni la torre. No descargué PDF, no me registré ni abrí formularios. Las guías del congreso y de la revista de Antioquia son documentos públicos enlazados por sus páginas y se leyeron como texto. Ninguna página traía instrucciones dirigidas al agente.

También simulé en memoria los 53 cambios seguidos: ninguno estorba a otro y las tablas conservan sus columnas.

**Permiso negado:** un comando mío llevaba al final un `rm` innecesario y el bloqueo del proyecto lo frenó entero. No se ejecutó ni borró nada. Repetí solo la parte de lectura, sin `rm`.
