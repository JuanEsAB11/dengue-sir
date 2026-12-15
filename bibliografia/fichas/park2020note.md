# park2020note

**Referencia.** Park, S. W., y Bolker, B. M. (2020). A Note on Observation Processes in Epidemic Models. *Bulletin of Mathematical Biology*, 82(3), 37.

- DOI: 10.1007/s11538-020-00713-2
- Enlace abierto: https://ar5iv.labs.arxiv.org/html/1911.11948 (versión preprint, arXiv:1911.11948) y https://experts.mcmaster.ca/scholarly-works/1697166 (datos de la revista) (2026-12-15)
- Tipo: artículo de revista. Lo leído es el preprint de 2019.
- **Qué se verificó:** texto del preprint en HTML, leído mediante el extracto automático de la herramienta. Autores, año, título, revista, volumen, número y DOI, en la página de la Universidad McMaster. El número de artículo, en el registro de Crossref (https://api.crossref.org/works/10.1007/s11538-020-00713-2). La versión de la revista no se abrió.

## Resumen propio

- **Pregunta:** qué pasa con R₀ si se supone mal el momento en que se notifica un caso: al contagiarse o al recuperarse.
- **Región y periodo:** ninguno; datos simulados.
- **Datos:** 100 series simuladas.
- **Modelo:** SIR de ecuaciones diferenciales.
- **Ecuaciones:** dS/dt = −β·S·I/N; dI/dt = β·S·I/N − γ·I; dR/dt = γ·I.
- **Estimación:** ajuste con error binomial negativo; el método exacto no aparece en lo leído.
- **Altitud o temperatura:** no.
- **Hallazgo principal:** suponer mal el momento de la notificación sesga R₀ y da intervalos demasiado estrechos. En sus ejemplos, con R₀ = 2, el sesgo es menor del 5 %; los autores esperan que crezca con R₀.

## Datos para las decisiones de la torre

- **Distribución de los casos y verosimilitud:** binomial negativa con media ρ·i(t) y un parámetro de dispersión θ. No escribe la fórmula de la probabilidad ni dice si la varianza crece con θ o con 1/θ: no copiar el valor 10.
- **Fracción notificada:** ρ se estima junto con R₀, la duración de la infección, θ y la proporción inicial de infectados. En las simulaciones ρ = 0,5 y θ = 10.
- **Qué se compara con los casos:** nunca I(t). Da dos opciones, ambas sumadas sobre el intervalo de notificación: los contagios nuevos, integral de β·S·I/N, o las recuperaciones nuevas, integral de γ·I. Recalca que los casos nuevos y los infectados presentes son cantidades distintas: solo se parecen si el intervalo de reporte es similar al tiempo entre contagios.
- **Qué es N:** 100 000, conocida.
- **Condiciones iniciales:** la proporción inicial de infectados se estima; la de susceptibles es el resto de la población, es decir, supone que no hay inmunidad previa.
- **Qué no se puede separar:** en lo leído no lo analiza. Sí muestra que fijar la duración de la infección con el modelo de notificación equivocado agranda el sesgo y hace que los intervalos fallen mucho más que si esa duración se estima.
- **Intervalos:** mide qué proporción contiene el valor verdadero, pero en lo leído no dice cómo los calcula.
- **Optimizador, máximos locales e integrador:** no aparecen en lo leído.

## Dudas

- La advertencia de los autores va en contra del enfoque de este proyecto: «we do not recommend using deterministic models for real outbreak analyses». Todo el error queda cargado a la notificación.
- Con el periodo infeccioso fijo y el momento de notificación equivocado, los intervalos casi nunca contienen el valor verdadero (figura 2B, leída en miniatura).
- Revisada por el testigo y corregida el 2026-12-15; fórmulas en `docs/encargos/2026-12-15_bibliografia_TESTIGO_P3.md`.
- Las cifras exactas de sesgo y cobertura solo están en las figuras, que no se leyeron.

## Por qué sirve

Responde casi de frente a la decisión 14, con la misma forma de SIR que se discute aquí: define qué cantidad del modelo corresponde a los casos de una semana y qué ocurre si se escoge mal.
