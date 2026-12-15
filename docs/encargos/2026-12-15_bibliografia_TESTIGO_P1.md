# Testigo · Encargo 02, pregunta P1: modelos de dengue ajustados a casos en Colombia

Fecha: 2026-12-15 · De: subagente `testigo` (no participó en la búsqueda) · Para: JuanEs
Revisado: cinco fuentes de P1 en `bibliografia/referencias.bib`, sus fichas y lo que dice de ellas
`docs/ESTADO_DEL_ARTE.md`. (`lopez2019forecasts` ya estaba revisada.)

## Veredicto

Las cinco existen y ninguna está inventada. Las cifras, tablas y ecuaciones copiadas en las fichas coinciden
con la fuente. Fallan dos frases (O2 y O3) y falta un DOI (M1). Lo que más pesa son omisiones que cambian decisiones.

| Clave | Veredicto | Lo que más pesa |
|-|-|-|
| `ospina2023mobility` | Con correcciones (**importantes**) | La fórmula de β(T) está mal impresa en el artículo: es 0,0943, no 0,00943 |
| `lizarralde2020sensitivity` | Con correcciones (**importantes**) | Su R₀ menor que 1 viene de cómo arranca el mosquito, y los autores desaconsejan ese R₀ |
| `catano2023disturbances` | Con correcciones (**importantes**) | La población del modelo no es la de Bello: 160 018 o 180 030 personas, no 407 000 |
| `becerra2026stochastic` | Se puede creer lo que dice la ficha, que es solo el resumen | El aviso de retractación es texto de plantilla |
| `medina2017difusion` | Con correcciones; **contenido sin comprobar** | Sí tiene DOI. Solo se puede leer el resumen |

La afirmación de que ningún modelo colombiano declara máxima verosimilitud **se sostiene** en las tres fuentes
que se pueden leer completas. De Becerra y Medina no se sabe (ver E1).

## 1. Comprobado, y cómo

### Para todas
- **DOI:** los cuatro del `.bib` responden en doi.org y llevan al trabajo. El de Medina, que faltaba, también responde.
- **Datos de publicación:** comparé autores, año, título, revista, volumen, número y páginas del `.bib` y de la ficha con
  Crossref (y Dialnet para Medina). Coinciden los cinco, salvo el DOI que falta.
  Crossref fecha Catano en 2022 porque salió en línea el 22 de diciembre; el número es de 2023, como dice la ficha.
- **Correcciones y retractaciones:** Crossref y OpenAlex no registran ninguna. Ospina tiene un registro de «New version»
  (2023-12-07) que apunta a su mismo DOI: no es una corrección.
- **Texto leído:** XML completo de Europe PMC para Ospina, Lizarralde y Catano; página de la editorial para Becerra;
  Dialnet y Crossref para Medina.
- **Código publicado por los autores:** leí, sin ejecutarlo, el de Lizarralde (github.com/drojasd/identifiabilityPaperPlos)
  y la página del de Catano (github.com/alexacl95/PulseTypeInputApplication).
- **Cálculos míos**, fuera del repositorio: los R₀, la población inicial, las funciones de temperatura, y el modelo 3 de
  Lizarralde integrado con `solve_ivp`.

### `ospina2023mobility`
- Las cinco ecuaciones, μ = 0,32288 por día, 365 días, 33 nodos y 27 municipios, 170 a 5400 m, descenso de gradiente,
  población efectiva y umbral ρ: coinciden.

### `lizarralde2020sensitivity`
- Tabla 3: los doce valores de β, γh = 1,750 y el intervalo de 0,5 a 1,75 coinciden. También 1880 casos, 1000 arranques, umbral de
  1,01, ajustes conservados (136, 158 y 476), Me0 = 44,6 y las ecuaciones humanas.
- Las dos frases sobre R₀ son literales: «none of the 1000 estimations achieved an R₀ greater than one» y «The median of the
  R₀ for these parameter combinations is between two and five».

### `catano2023disturbances`
- Tabla 2: los nueve valores de β y γ coinciden. También 265 y 93 semanas, 2420, 1400 y 640 estimaciones, 5 %, 30 %,
  Hi(0) = 8, Hr(0) = 0, 1450 m, 21,7 °C y las ecuaciones humanas.

### `becerra2026stochastic` y `medina2017difusion`
- Todo lo que dicen las fichas está en el resumen, los pies de figura o los datos de la página.

### Dudas de las fichas que quedan resueltas

| Ficha | Duda | Respuesta | Dónde |
|-|-|-|-|
| Lizarralde | ¿Hit = θh·He es derivada? | **Sí: dHit/dt = θh·He.** La igualdad está impresa así, sin punto, pero el código dice `diff(Hit) == theta_h*He`. Con los valores de la tabla, mi integración acumula unos 1900 casos frente a 1880 reales | `apolomodel7.m` |
| Lizarralde | ¿R₀ lleva raíz? | **Sí.** Fórmula en la sección 4 | Ecuación 15 (imagen) y `R_0.m` |
| Lizarralde | ¿De qué estimaciones habla el R₀ < 1? | De los ajustes a Bello. El «entre 2 y 5» es de 100 000 combinaciones al azar, sin datos | Discusión y figura 4 |
| Lizarralde | Valor de H | **No hay uno.** H es la suma de los iniciales y cambia en cada ajuste: 383 273, 385 460 y 399 467 en los mejores (cálculo mío) | Tabla 3 y `apolomodel7.m` |
| Lizarralde | Hi0 | Fijo en 8, igual que Hit(0) | `Range7.mat` |
| Catano | Expresión de R₀ | Con raíz; sección 4 | Ecuación A1 |
| Catano | ¿H = 407 000? | **No.** Ver C1 | Código |
| Catano | Qué se compara | Hi, por supuesto expreso: «Hi corresponds to the reported dengue cases» | Sección 2.3 |
| Ospina | β(T) frente a 0,227 | Errata del artículo. Ver O1 | Fuente original, ecuación 2 |
| Ospina | 33 nodos y 27 municipios | 27 de Caldas más 6 vecinos. Ver O2 | Sección 3.2 |
| Ospina | Qué se ajusta | Solo nombra los mosquitos infectados en época de lluvias, municipio por municipio. Lo demás sale de la temperatura o de otras fuentes | Secciones 2.1.1 y 3.2 |
| Becerra | ¿Retractado? | **No hay ningún indicio.** Ver B1 | Cinco registros |

## 2. No coincide

### Gravedad alta

**O1. `ospina2023mobility`: la fórmula de β(T) tiene una errata en el artículo.**
- Imprime β(T) = 0,0043·T + **0,00943**. A 31 °C da 0,143, no los 0,227 que usa el propio artículo.
- La fuente que cita (Liu-Helmersson y otros, 2014, DOI 10.1371/journal.pone.0089783, ecuación 2) dice
  a(T) = 0,0043·T + **0,0943**, que a 31 °C da 0,2276.
- Usar la impresa reduciría la tasa de picadura casi a la mitad: a 21 °C, 0,100 en vez de 0,185 por día.
- **Importa para la altitud (decisión 7):** esa recta se midió entre 21 y 32 °C, con R² = 0,08. Los autores originales la
  extienden hasta 12,4 °C. Por debajo de 21 °C, que es la zona de montaña, no hay medición detrás.

Cambios:
- Ficha, «β». Donde dice «Ese coeficiente no cuadra con el valor de 0,227 a 31 °C que da el mismo artículo: cotejar en el PDF y en
  la fuente original.», poner «Es una errata: la fuente original (10.1371/journal.pone.0089783, ecuación 2) dice
  0,0043·T + 0,0943, que sí da 0,228 a 31 °C. Se midió entre 21 y 32 °C (R² = 0,08) y se extendió hasta 12,4 °C».
- `ESTADO_DEL_ARTE.md`, decisión 7, «β según la temperatura, en contra»: agregar «La tasa de picadura que usa
  `ospina2023mobility` se midió entre 21 y 32 °C; por debajo es una extensión. Su fórmula impresa tiene una errata».

**C1. `catano2023disturbances`: la población del modelo no es la de Bello.**
- En el código, H es la suma Hs + He + Hi + Hr. Con Hr(0) = 0 y los valores de la tabla 2 (cálculo mío):

| | Caso A | Caso B | Caso C |
|-|-|-|-|
| Hs(0) | 358 000 | 160 000 | 180 000 |
| H = suma inicial | 358 008 | 160 018 | 180 030 |
| Frente a 407 000 | 88 % | 39 % | 44 % |

- En la práctica estiman una **población expuesta**, aunque el artículo llama a H «the total human population». Al añadir un pulso, esa
  población baja a menos de la mitad.
- Afecta las decisiones 5 y 15: fijar R(0) = 0 y estimar S(0) equivale a estimar N.

Cambios:
- Ficha, «Qué es N». Donde dice «El artículo da unos 407 000 habitantes para Bello, pero no dice que ese sea el valor de H.», poner
  «En el código H es la suma de los compartimentos: 358 008, 160 018 y 180 030 en los casos A, B y C, no los 407 000
  habitantes de Bello. De hecho estima una población expuesta».
- Ficha, «Condiciones iniciales». Donde dice «(en el caso C, Hs(0) = 180 000)», poner «(Hs(0) = 358 000, 160 000 y 180 000 en
  los casos A, B y C)».
- `ESTADO_DEL_ARTE.md`, decisión 5, «Fracción susceptible, a favor»: agregar «`catano2023disturbances` fija R(0) = 0 y estima S(0):
  su población queda entre el 39 y el 88 % de la de Bello».

**L1. `lizarralde2020sensitivity`: falta por qué R₀ sale menor que 1 en un brote real.**
- El ajuste arranca con 1 200 000 mosquitos, el tope permitido. El equilibrio es de unos 9600 (Λ/μm, cálculo mío): 125 veces menos.
  El brote lo produce esa caída inicial, que los autores llaman «initial pulse effect».
- Por eso concluyen que este R₀ «does not seems like an appropriate strategy» cuando el mosquito está lejos del equilibrio.
- Además, hay que fijar 4, 3 y 1 parámetros en los modelos 1, 2 y 3 para que sean identificables **aun con datos sin ruido**.
- Afecta la decisión 6: con solo casos humanos, los mosquitos iniciales pueden explicar el brote y R₀ deja de significar algo.

Cambios:
- Ficha, «R₀». Al final agregar «Los autores lo atribuyen a que el ajuste arranca con 1 200 000 mosquitos, el tope del intervalo, muy
  lejos del equilibrio, y advierten que este R₀ no es apropiado en ese caso».
- Ficha, «Por qué sirve». Donde dice «y un R₀ menor que 1 en un brote real.», poner «y un R₀ menor que 1 en un brote real, causado por
  una población inicial de mosquitos muy alta».
- Ficha, «Hallazgo principal»: agregar «Aun sin ruido, hay que fijar 4, 3 y 1 parámetros para que cada modelo sea identificable».
- `ESTADO_DEL_ARTE.md`, decisión 6, «Con mosquito, en contra»: agregar «En `lizarralde2020sensitivity` el brote se explica por una
  población inicial de mosquitos en el tope de su intervalo, y R₀ sale menor que 1».

### Gravedad media

**O2. `ospina2023mobility`: el texto sí explica los 33 nodos.**
- «The department comprises 27 municipalities, among which ten have direct connections with six other municipalities in
  neighboring departments.» 27 + 6 = 33.
- Ficha, «Región y periodo». Donde dice «el texto principal no explica la diferencia», poner «los otros seis son municipios vecinos de
  otros departamentos».

**O3. `ospina2023mobility`: aislar a veces sí reduce los casos.**
- El resumen dice que aislar ciertos nodos logra «a reduction of up to 2.5% of dengue cases». Aislar La Dorada quita 26 casos. Lo que
  los aumenta (2,36 %) es aislar toda la red.
- `ESTADO_DEL_ARTE.md`, tabla. Donde dice «aislar los municipios no los reduce», poner «aislar toda la red los aumenta 2,36 %, y
  aislar solo La Dorada los reduce cerca de 2,5 %».

**O4. `ospina2023mobility`: faltan los casos de Caldas, que pesan en la decisión 1.**
- El artículo da «actual dengue cases (1033 cases)» para el departamento. Comparado con Bello, 1880 en un solo municipio y poco más de
  un año, es poco para repartir entre zonas y semanas (deducción).
- Es un dato con cautela: la sección 3.2 dice que 1033 es lo **simulado**, y la conclusión que lo simulado es 1039 y 1033 lo real.
- Ficha, «Datos»: agregar «1033 casos en el departamento en 2015 según la conclusión (la sección 3.2 llama 1033 a lo simulado)».
- `ESTADO_DEL_ARTE.md`, decisión 1, Caldas, «Qué falta». Donde dice «Usa totales anuales, no la curva semanal», poner «Usa totales
  anuales, no la curva semanal. Solo unos 1033 casos en 2015».

**O5. `ospina2023mobility`: la «validación» no parece independiente.**
- Se compara con 2015 «after calibrating the parameters», y la correlación sale cercana a 1. Se calibran los mosquitos infectados de cada
  municipio, es decir, al menos un número libre por cada dato anual: el acuerdo es casi obligado (deducción).
- Ficha, «Hallazgo principal». Donde dice «el modelo reproduce la distribución de casos de 2015 entre municipios», poner «el modelo, ya
  calibrado, reproduce la distribución de casos de 2015 entre municipios; no está claro que sea una prueba independiente».
- `ESTADO_DEL_ARTE.md`, tabla. Donde dice «Reproduce cómo se repartieron los casos de 2015», poner «Ya calibrado, reproduce cómo se
  repartieron los casos de 2015».

**L2. `lizarralde2020sensitivity`: casos acumulados y fórmula de R₀, resueltos.**
- Ficha, «Qué se compara con los casos». Donde dice «El texto web la escribe como Hit = θh·He y no como derivada: por confirmar en el
  PDF.», poner «Es dHit/dt = θh·He: el artículo la imprime sin el punto, pero el código la define como derivada».
- Ficha, «Por cotejar con el PDF». Quitar la línea y poner «R₀ lleva raíz cuadrada (ecuación 15)».
- Ficha, «Qué es N». Donde dice «Valor de H: por confirmar.», poner «H no se fija: es la suma de los iniciales estimados, entre 383 000 y
  399 000 en los mejores ajustes».

**L3. `lizarralde2020sensitivity`: los valores de R₀ del texto no salen de su fórmula.**
- El texto dice que la mayoría está entre 0,5 y 0,6. Con la ecuación 15 y la tabla 3 obtengo:

| | Modelo 1 | Modelo 2 | Modelo 3 |
|-|-|-|-|
| R₀, mejor ajuste / medianas | 0,734 / 0,796 | 0,718 / 0,764 | 0,708 / 0,733 |
| R₀², igual orden | 0,539 / 0,633 | 0,516 / 0,584 | 0,501 / 0,537 |

- Las figuras del código publicado también van de 0,71 a 0,81. Parece que el texto olvidó la raíz (deducción). Sigue siendo menor que 1.
- Ficha, «R₀»: agregar «El texto dice 0,5 a 0,6, pero su fórmula y su código dan 0,7 a 0,8: no citar ese rango».

**L4. `lizarralde2020sensitivity`: falta su argumento contra comparar I(t), que es la decisión 14.**
- Usan los contagios que pasan a infecciosos porque el dato semanal son casos **nuevos**: «it is not possible to know how many
  humans were infected for a given time».
- Catano, con parte del mismo equipo y el mismo municipio, compara Hi. Las dos fuentes se contradicen.
- No es un detalle: en el modelo 3, mi integración da un pico de 34 infectados presentes y 60 casos nuevos por semana.
- `ESTADO_DEL_ARTE.md`, decisión 14. Donde dice «`lizarralde2020sensitivity` los usa.», poner «`lizarralde2020sensitivity` los usa, y
  acumula los que pasan a ser infecciosos porque el dato semanal son casos nuevos, no infectados presentes».

**L5. `lizarralde2020sensitivity`: supone inmunidad previa.**
- Los recuperados iniciales se buscan entre 81 405 y 158 809, cerca del 20 al 39 % de la población (porcentaje mío).
- Ficha, «Condiciones iniciales»: agregar «Hi0 = 8. Hr0 se busca entre 81 405 y 158 809: supone entre 20 y 39 % de inmunes».

**C2. `catano2023disturbances`: R₀, resuelto.** Con los valores nominales de la tabla 2 (cálculo mío, sin pulsos):

| | Caso A | Caso B | Caso C |
|-|-|-|-|
| R₀ (ecuación A1) | 0,24 | 0,99 | 0,99 |

- Los tres quedan por debajo de 1 en un municipio con dos brotes. B y C no se distinguen de 1 con las cifras redondeadas.
- Refuerza L1. El artículo no da ni comenta estos valores.
- Ficha, «R₀». Donde dice «da la expresión (apéndice A), pero ningún valor numérico.», poner «da la expresión con raíz (ecuación A1), sin
  valores. Con la tabla 2 salen 0,24, 0,99 y 0,99 (cálculo propio)».
- Ficha, «Por cotejar con el PDF»: quitar la línea; las ecuaciones humanas y la de R₀ ya están cotejadas con el XML.

**C3. `catano2023disturbances`: dos límites que la ficha no dice.**
- **El caso A es un ajuste dudoso.** Los autores dicen que α, θm, θh y μe quedaron en el borde. Su γh de 0,328 equivale a 21 días de
  infección, y el límite inferior era 0,3. El salto de γ no mide solo el pulso: también cambian βh, βm y S(0).
- **El tercer pulso hace negativa la mortalidad del mosquito:** 0,536 − 0,712 = −0,176 por semana. Lo reconocen: actúa como una
  entrada de mosquitos, también infectados.
- Ficha, «Por qué sirve». Donde dice «añadir un solo pulso multiplica γ por cinco:», poner «añadir un solo pulso multiplica γ por cinco (aunque
  el ajuste sin pulso quedó con varios parámetros en el borde):».
- Ficha, «Hallazgo principal»: agregar «Para el segundo brote necesita un pulso que vuelve negativa la mortalidad del mosquito».

**C4. `catano2023disturbances`: aviso de datos personales (regla 4).**
- Su repositorio ofrece `RawDataDengueCases.csv`, que según su propia descripción trae una fila por persona diagnosticada, con fechas.
  **No lo abrí.** Conviene no descargarlo.
- Ficha, «Datos para las decisiones»: agregar «El repositorio del código incluye registros por persona: no descargarlos».

**B1. `becerra2026stochastic`: el aviso de retractación es texto de plantilla.**
- El mismo aviso, sin fecha ni enlace, aparece en ese sitio en los dos artículos vecinos que abrí (10.3934/mbe.2026010 y .2026012).
- No hay retractación en la editorial, Crossref, PubMed (41611297, «Journal Article») ni OpenAlex.
- Ficha, «Aviso por resolver». Cambiar todo el punto por «**Aviso resuelto (2026-12-15):** el texto de retractación de journal.hep.com.cn es
  de plantilla y sale también en otros artículos. Ni la editorial, ni Crossref, ni PubMed registran retractación».
- `.bib`. Donde dice «Verificado solo el resumen. Aviso de retractacion dudoso en un sitio espejo: confirmar antes de citar», poner
  «Verificado solo el resumen».

**M1. `medina2017difusion`: sí tiene DOI.**
- Es **10.25054/01247905.1415**. Responde en doi.org y lleva a la revista.
- Ficha. Donde dice «DOI: no aparece en la página.», poner «DOI: 10.25054/01247905.1415».
- `.bib`: agregar `doi = {10.25054/01247905.1415}`.

**M2. `medina2017difusion`: el modelo de partida no es de dengue.**
- La referencia que Crossref lista para Sebastián (2010) es «Modelización matemática de la difusión de una epidemia de peste porcina entre
  granjas». No se sabe si las tres ecuaciones cuentan personas o lugares.
- Ficha, «Modelo». Donde dice «lo adaptan de un trabajo de Sebastián (2010).», poner «lo adaptan de un trabajo de Sebastián (2010) sobre
  peste porcina entre granjas».
- Ficha, «Por qué sirve». Donde dice «Es lo más parecido en herramientas a este proyecto», poner «Podría ser lo más parecido en herramientas
  a este proyecto».

### Gravedad baja

- **E1. `ESTADO_DEL_ARTE.md`, «Lo que no encontramos», punto 2.** Es correcto, con un matiz: Lizarralde dice que, con errores normales, su
  suma de cuadrados «is essentially the likelihood function». En otras filas el documento llama a eso «máxima verosimilitud, errores
  normales». Después de «descenso de gradiente.» agregar «Mínimos cuadrados equivale a máxima verosimilitud con errores normales de varianza
  constante. De dos de los seis (`becerra2026stochastic` y `medina2017difusion`) no se conoce el método».
- **Becerra, método:** cita SciPy y a Branch, Coleman y Li (1999), el método que SciPy usa para mínimos cuadrados con límites. Es probable
  que estime así (deducción). Ficha, «Método de estimación»: agregar «sus referencias sugieren mínimos cuadrados con SciPy».
- **Becerra, «Modelo»:** también hace simulaciones sin azar (figura 4).
- **Ospina, «Región y periodo»:** «seguimiento de municipios de alta incidencia entre 2015 y 2019» dice de más. Poner «los cuatro municipios
  con más casos entre 2015 y 2019 se usan para probar restricciones».
- **Ospina, rarezas de la fuente:** en el ejemplo usa μ = 0,329 y no 0,32288. También atribuye un ρ mayor y otro menor que 1 a dos casos que
  solo cambian en los infectados iniciales, de los que ρ no depende.
- **Semana inicial en Bello:** Lizarralde empieza en la semana 49 de 2009 con 8 casos, y Catano en la 48, también con 8. Las fichas copian bien.

## 3. No pude comprobar, y por qué

- **Medina, todo menos el resumen.** No hay HTML en Dialnet, solo PDF. La revista Entornos muestra un control antirrobots, que no pasé.
  Siguen sin confirmar ecuaciones, N, unidades, método y fuente de los datos.
- **Becerra, ecuaciones, parámetros y estimación.** La pestaña «Full Text(HTML)» de la editorial está vacía; el texto solo está en PDF.
- **Ospina, suplemento S1 (PDF):** condiciones iniciales de Caldas, mosquitos calibrados, temperatura y casos por municipio. Tampoco si los
  1033 casos son los reales, ni si en Caldas usaron la fórmula de β correcta (el ejemplo a 31 °C sí).
- **Retraction Watch directamente.** No la consulté; Crossref y OpenAlex no marcan nada.
- **Lizarralde, figura S3 (PDF):** usé las figuras equivalentes de su código.
- **Catano:** no repetí sus ajustes. Los R₀ usan medianas redondeadas, que no forman un ajuste real.

Ninguna página leída traía instrucciones dirigidas a mí. No hubo permisos negados. Europe PMC falló con error 500 y 503 y respondió al
reintentar.

## 4. Fórmulas transcritas

### Ospina (ecuaciones 1 a 6; tiempo en días, T en °C)
$$\dot S_m = \Lambda_m - \frac{\beta\lambda_m I_h}{N_h}S_m - \delta_m S_m, \qquad \dot I_m = \frac{\beta\lambda_m I_h}{N_h}S_m - \delta_m I_m$$
$$\dot S_h = \Lambda_h - \frac{\beta\lambda_h I_m}{N_h}S_h - \delta_h S_h, \quad \dot I_h = \frac{\beta\lambda_h I_m}{N_h}S_h - \mu I_h - \delta_h I_h, \quad \dot R_h = \mu I_h - \delta_h R_h$$
$$\rho = \sqrt{\frac{\beta^2\lambda_m\lambda_h}{\delta_m(\delta_h + \mu)}\,\frac{N_m^*}{N_h^*}}, \qquad N_h = S_h + I_h + R_h$$

| Función | Impresa en Ospina | Rango |
|-|-|-|
| β(T), por día | 0,0043·T + 0,00943 (**errata: es 0,0943**) | 12,4 a 32 |
| λm(T) | 0,0729·T − 0,9037; vale 1 por encima de 26,1 | 12,4 a 32,5 |
| λh(T) | 0,001044·T·(T − 12,286)·√(32,461 − T) | 12,286 a 32,461 |
| δm(T), por día | 0,8692 − 0,1590·T + 0,01116·T² − 3,408·10⁻⁴·T³ + 3,809·10⁻⁶·T⁴ | 10,54 a 33,41 |

A 31 °C las dos últimas me dan 0,732 y 0,0299, como el artículo (0,732 y 0,0298).

### Lizarralde (modelo 3 y ecuación 15; tiempo en semanas)
$$\dot M_s = \Lambda - \beta_m\frac{H_i}{H}M_s - \mu_m M_s, \quad \dot M_e = \beta_m\frac{H_i}{H}M_s - (\theta_m + \mu_m)M_e, \quad \dot M_i = \theta_m M_e - \mu_m M_i$$
$$\dot H_s = \mu_h H - \beta_h\frac{M_i}{M}H_s - \mu_h H_s, \qquad \dot H_e = \beta_h\frac{M_i}{M}H_s - (\theta_h + \mu_h)H_e$$
$$\dot H_i = \theta_h H_e - (\gamma_h + \mu_h)H_i, \qquad \dot H_r = \gamma_h H_i - \mu_h H_r, \qquad \dot H_{it} = \theta_h H_e \ \text{(del código)}$$
$$R_0 = \sqrt{\frac{\beta_m\beta_h\theta_m\theta_h}{\mu_m(\theta_m + \mu_m)(\theta_h + \mu_h)(\gamma_h + \mu_h)}}$$

Es la misma para los tres modelos. Como dividen por el total de mosquitos, este R₀ no depende de cuántos mosquitos haya por persona;
el ρ de Ospina sí (deducción, útil para la decisión 6).

### Catano (ecuaciones 1, 2 y A1; tiempo en semanas)
$$\dot E = \delta\left(1 - \frac{E}{C}\right)M - (\gamma_e + \mu_e + u_e)E, \quad \dot L = \gamma_e E - (\gamma_l + \mu_l + u_l)L, \quad \dot P = \gamma_l L - (\gamma_p + \mu_p + u_p)P$$
$$\dot M_s = f\gamma_p P - \frac{\beta_m H_i M_s}{H} - (\mu_m + u_m)M_s, \quad \dot M_e = \frac{\beta_m H_i M_s}{H} - (\theta_m + \alpha\mu_m + u_m)M_e, \quad \dot M_i = \theta_m M_e - (\alpha\mu_m + u_m)M_i$$
$$\dot H_s = \mu_h H - \frac{\beta_h M_i H_s}{M} - \mu_h H_s - u_v H_s, \qquad \dot H_e = \frac{\beta_h M_i H_s}{M} - (\theta_h + \mu_h)H_e$$
$$\dot H_i = \theta_h H_e - (\gamma_h + \mu_h)H_i, \qquad \dot H_r = \gamma_h H_i - \mu_h H_r + u_v H_s$$
$$u_m = \sum_j u_{m_j}, \quad u_{m_j} = A_{c_j} \text{ si } t_{0c_j} \le t \le t_{0c_j} + \Delta t_{c_j}, \text{ y } 0 \text{ en otro caso}$$
$$R_0 = \sqrt{\frac{\beta_h\beta_m\theta_h\theta_m}{\alpha\mu_m(\gamma_h + \mu_h)(\mu_h + \theta_h)(\theta_m + \alpha\mu_m)}}$$

### Tasa de picadura original (Liu-Helmersson y otros, 2014, ecuación 2)
$$a(T) = 0{,}0043\,T + 0{,}0943 \quad (\text{día}^{-1}), \qquad 21 \le T \le 32\ °C$$
