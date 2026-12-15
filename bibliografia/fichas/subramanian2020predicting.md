# subramanian2020predicting

**Referencia.** Subramanian, R., Romeo-Aznar, V., Ionides, E., Codeço, C. T., y Pascual, M. (2020). Predicting re-emergence times of dengue epidemics at low reproductive numbers: DENV1 in Rio de Janeiro, 1986–1990. *Journal of the Royal Society Interface*, 17(167), 20200273.

- DOI: 10.1098/rsif.2020.0273
- Enlaces (2026-12-15): texto en XML en el repositorio público de la NSF, https://par.nsf.gov/biblio/10162243/media/xml; volumen, número y DOI en https://api.crossref.org/works/10.1098/rsif.2020.0273
- Tipo: artículo de revista.
- **Qué se verificó:** texto principal en XML, con símbolos dañados, leído mediante el extracto automático de la herramienta en dos consultas. No se leyeron las ecuaciones completas ni el suplemento. La página de la revista no abrió.

## Resumen propio

- **Pregunta:** cuántos años pasan antes de que el dengue vuelva a brotar cuando el número de reproducción es bajo.
- **Región y periodo:** Río de Janeiro, Brasil; invasión del serotipo 1, de 1986 a 1990.
- **Datos:** casos notificados por mes.
- **Modelo:** SIR con azar, solo en humanos, con contagio que cambia según la época del año. El modelo con mosquito solo se usa como comparación, en el suplemento.
- **Ecuaciones:** R₀ = β₀/γ y β(t) = β₀·(1 + δ·sen(ω·t + φ)), en el texto principal. El resto, en los métodos y el suplemento.
- **Estimación:** por verosimilitud, con casos binomiales negativos y una fracción notificada.
- **Altitud o temperatura:** no aparecen como variables en lo leído.
- **Hallazgo principal:** el modelo de toda la ciudad predice un regreso mucho más tardío que el observado. El agotamiento de susceptibles no basta para explicarlo.

## Datos para la decisión 17 (valor de γ)

- **Cómo trata γ:** en el ajuste principal lo fija con la literatura. Después hace un perfil sobre él como análisis de sensibilidad (figura S9, sin leer).
- **Justificación:** escoge una duración de la infección igual al límite superior de dos periodos humanos sumados: el anterior a ser infeccioso (4 a 10 días) y el infeccioso (2 a 7 días).
- **Valor numérico:** γ = 1/17 por día, o 0,41 por semana, con duración exponencial de media 17 días (métodos de la versión de la revista, PMC7328382, leída por el testigo).
- **Qué significa aquí 1/γ:** un periodo humano alargado. Junta la incubación y los síntomas en la persona, en un solo compartimento, y supone que el mosquito se equilibra rápido con las personas. No es el tiempo entre contagios: que se parezca a los 15 a 17 días es coincidencia de números, no un dato que los respalde.
- **Advertencia útil:** distintas combinaciones de contagio y duración pueden dar el mismo R₀.
- **R₀ ajustado:** de 1,79 a 2,09 en la época de transmisión y de 0,31 a 0,52 fuera de ella.
- **Temperaturas de 1000 a 2000 m en Colombia:** no. Es una ciudad costera.

## Dudas

- El contagio estacional explica parte de la bajada del brote, cosa que el SIR del proyecto no tiene.

## Por qué sirve

Es un SIR de dengue solo en humanos, ajustado por verosimilitud con binomial negativa y fracción notificada, muy cercano al del proyecto. Su 1/γ es mayor que el periodo infeccioso humano habitual, y eso ofrece un precedente publicado.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_gamma_TESTIGO.md`.
