# pandey2013comparing

**Referencia.** Pandey, A., Mubayi, A., y Medlock, J. (2013). Comparing vector-host and SIR models for dengue transmission. *Mathematical Biosciences*, 246(2), 252-259.

- DOI: 10.1016/j.mbs.2013.10.007
- Enlace: registro con resumen en Europe PMC, https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=DOI:10.1016/j.mbs.2013.10.007&resultType=core&format=json (2026-12-15)
- Tipo: artículo de revista, de pago.
- **Qué se verificó:** solo el resumen y los datos bibliográficos. El repositorio de la universidad de los autores mostró un control contra robots y no se insistió.

## Resumen propio

- **Pregunta:** si cambia lo que se concluye sobre el dengue cuando el mosquito se modela aparte o queda dentro de la tasa de contagio.
- **Región y periodo:** Tailandia; el periodo no está en el resumen.
- **Datos:** casos de dengue hemorrágico.
- **Modelo:** uno sencillo con mosquito y personas, y un SIR.
- **Estimación:** bayesiana, por MCMC, con selección de modelos.
- **Altitud o temperatura:** no lo dice el resumen.
- **Hallazgo principal:** el SIR describe los datos bastante mejor según la selección de modelos. Los autores concluyen que para algunas poblaciones puede no hacer falta el mosquito explícito.

## Datos para la decisión 17 (valor de γ)

- **Valor de γ o del periodo infeccioso:** no está en el resumen. Por confirmar.
- **Error al pasar del modelo con mosquito al SIR:** el resumen no da cifras. Un buscador mostró un fragmento del texto con R₀ de 1,57 con mosquito y 1,10 con SIR (máxima verosimilitud). **Por confirmar: no se abrió el texto y no se puede citar.**
- **Temperaturas de 1000 a 2000 m en Colombia:** no aplica.

## Dudas

- Que el SIR ajuste mejor no significa que su R₀ o su γ sean correctos: puede ajustar bien con un valor sesgado (deducción).
- Son casos de dengue hemorrágico de un país con transmisión permanente, no un brote.

## Por qué sirve

Es la comparación directa entre un SIR solo en humanos y un modelo con mosquito, con los mismos datos de dengue. Apoya usar un SIR sencillo, pero no resuelve qué γ fijar.

Revisada por el testigo el 2026-12-15: `docs/encargos/2026-12-15_gamma_TESTIGO.md`.
