# bergstrom2025identifiability

**Referencia.** Bergström, F., Favero, M., y Britton, T. (2026). Identifiability in Epidemic Models with Prior Immunity and Under-Reporting. *Bulletin of Mathematical Biology*, 88(6), 90.

- DOI: 10.1007/s11538-026-01656-w
- Enlace abierto: https://arxiv.org/html/2506.07825v1 (preprint, arXiv:2506.07825) y https://api.crossref.org/works/10.1007/s11538-026-01656-w (datos de la revista) (2026-12-15)
- Tipo: artículo de revista de 2026. **Lo leído es la versión 1 del preprint, del 9 de junio de 2025**; la clave conserva ese año. Hay una versión 2, del 1 de junio de 2026, que no se leyó.
- **Qué se verificó:** texto del preprint en HTML, leído mediante el extracto automático de la herramienta. Los datos de la revista, en el registro de Crossref. La versión de la revista no se abrió.

## Resumen propio

- **Pregunta:** si con solo los casos notificados se pueden conocer a la vez la tasa de contagio, la fracción que se notifica y la fracción ya inmune al empezar.
- **Región y periodo:** ninguno; teoría y 100 brotes simulados.
- **Datos:** simulados, con 10 000 personas, 40 % de notificación y 30 % de inmunes.
- **Modelo:** SIR con notificación incompleta e inmunidad previa, en versión con azar y en su límite de ecuaciones diferenciales.
- **Ecuaciones:** para los infecciosos notificados, dIr/dt = β*·Ir·S/n − γ·Ir.
- **Estimación:** no usa una verosimilitud para los casos notificados; estima la velocidad de crecimiento y el tamaño final, y despeja los parámetros.
- **Altitud o temperatura:** no.
- **Hallazgo principal:** con solo casos notificados los tres no se pueden separar, ni siquiera con datos perfectos. Si se conoce uno por otra vía, los otros dos sí se recuperan.

## Datos para las decisiones de la torre

- **Distribución de los casos y verosimilitud:** dice que con solo casos notificados no hay una verosimilitud explícita sencilla para el modelo con azar.
- **Fracción notificada (p):** no se puede estimar sola. Hace falta información extra, como una encuesta que mida la inmunidad previa o la propia p.
- **Qué se compara con los casos:** los contagios notificados acumulados y la fracción final notificada.
- **Qué es N:** la población, conocida. La fracción inmune π hace que los susceptibles iniciales sean menos que N.
- **Condiciones iniciales:** la fracción inicial de infecciosos notificados se da por conocida (0,001). No estudia el caso en que se desconoce.
- **Qué no se puede separar (teorema 1):** dos juegos de parámetros dan la misma curva de casos cuando coinciden en β/p y en β(1 − π). Supone **γ conocida**.
- **Intervalos:** ninguno; da medias y desviaciones de 100 simulaciones.
- **Optimizador e integrador:** no los dice. Los brotes se simulan con el algoritmo de Gillespie.

## Dudas

- De β(1 − π) fijo se sigue que el número de reproducción efectivo al inicio, β(1 − π)/γ, sí quedaría determinado, y R₀ = β/γ no. El artículo define R_E = β(1 − π)/γ; que quede determinado con γ conocida se sigue del teorema 1. También queda determinado p(1 − π). **Suponer π = 0 da R_E, no R₀.**
- Si se fija p en un valor equivocado y se estima π, la curva es la misma y R₀ queda multiplicado por ese error (deducción, comprobada con dos integraciones independientes).
- El ejemplo de la figura 3 (p = 0,24; β = 1,14) está mal: debe ser 0,28 y 1,33. El teorema sí es correcto.
- Revisada por el testigo y corregida el 2026-12-15; fórmulas en `docs/encargos/2026-12-15_bibliografia_TESTIGO_P3.md`. El testigo cotejó el teorema 1 con la versión de la revista, abierta en https://link.springer.com/article/10.1007/s11538-026-01656-w: es el mismo. Exige también el mismo número inicial de infectados notificados.

## Por qué sirve

Es una demostración, no una simulación, de que la fracción notificada y la fracción susceptible no se pueden estimar ambas con los casos del SIVIGILA solos. Toca a la vez las decisiones 5, 8 y 15.
