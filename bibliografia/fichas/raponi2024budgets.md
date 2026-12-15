# raponi2024budgets

**Referencia.** Raponi, E., Rakotonirina, N. C., Rapin, J., Doerr, C., y Teytaud, O. (2025). Optimizing with Low Budgets: a Comparison on the Black-box Optimization Benchmarking Suite and OpenAI Gym. *IEEE Transactions on Evolutionary Computation*, 29(1), 91-101. Leída la versión 3 de arXiv, del 2 de enero de 2024.

- DOI: 10.1109/TEVC.2023.3346788 (tomado de la página de arXiv; la página de la revista no se abrió)
- Enlaces abiertos: https://arxiv.org/abs/2310.00077 (datos de la referencia) y https://arxiv.org/html/2310.00077v3 (texto) (2026-12-15)
- Tipo: artículo de revista, leído como preprint. Año, volumen, número y páginas, del registro de Crossref (https://api.crossref.org/works/10.1109/TEVC.2023.3346788), consultado el 2026-12-15. La clave conserva 2024, el año de la versión leída.
- **Qué se verificó:** texto en HTML, mediante el extracto automático de la herramienta.

## Resumen propio

- **Pregunta:** qué optimizadores funcionan mejor cuando se permiten pocas evaluaciones.
- **Región y periodo:** no aplica.
- **Datos:** 24 funciones de prueba sin ruido (colección BBOB) y tareas de control de OpenAI Gym.
- **Modelo:** ninguno epidémico ni de ecuaciones diferenciales.
- **Método:** comparación de muchos optimizadores con el mismo número de evaluaciones.
- **Altitud o temperatura:** no aplica.
- **Hallazgo principal:** la optimización bayesiana rinde bien con presupuestos pequeños, pero cuesta más cómputo, y otras familias la superan cuando se permiten más evaluaciones.

## Datos para las decisiones de la torre

- **Optimización o inferencia:** optimización bayesiana frente a otros optimizadores. No trata inferencia.
- **Qué función se optimiza:** funciones de prueba y la recompensa de las tareas de control. No es una verosimilitud.
- **Número de parámetros:** 2, 3, 5, 10, 20 y 40 en BBOB; de 8 a 264 en Gym. Intervalos: no se anotaron.
- **Costo de cada evaluación:** no se anotó; el tiempo que reportan es el total de las corridas.
- **Número de evaluaciones:** 10 y 100 por cada parámetro en BBOB; de 25 a 400 en Gym, y hasta 3.200 en el apéndice.
- **Con qué se comparó:** nueve programas, la mayoría de optimización bayesiana (BO, AX, SMAC, HyperOpt, Optuna, Turbo y otros), frente a CMA-ES, Cobyla, enjambre de partículas, evolución diferencial y búsqueda al azar. Nelder-Mead no aparece en lo leído.
- **Qué resultó:**
  - BBOB: con 10 evaluaciones por parámetro ganan Cobyla y NGOpt; con 100 por parámetro, variantes de CMA-ES y NGOpt. La optimización bayesiana no queda primera en ningún caso de BBOB. Con 100 por parámetro, AX, BO, LA-MCTS y Optuna se excluyeron por lentos: no compitieron.
  - Gym: la optimización bayesiana es la más fuerte con el presupuesto más bajo, y pierde terreno al crecer este.
- **Tiempo total (tabla I, 10 evaluaciones por parámetro):** Cobyla, 16 s con dos parámetros. Con dos parámetros: BO 1087 s, LA-MCTS 389 s, SMAC 5978 s y AX 32 267 s. Los de más de 20.000 s son con diez parámetros.
- **Ruido en el objetivo:** BBOB no tiene; Gym fija el azar con una semilla por corrida.
- **Programa:** varios, reunidos en Nevergrad.
- **Intervalos para los parámetros:** no aplica.
- **Limitaciones declaradas:** los resultados cambian mucho según la colección de pruebas y la escala de las variables, y por eso no dan recomendaciones generales para Gym.

## Dudas

- El nombre del segundo autor cambia entre arXiv y el texto. Se usa el de Crossref: nombre «Nathanaël Carraz», apellido «Rakotonirina».
- Lo leído es el preprint; la versión final de la revista no se pudo abrir. Corregida el 2026-12-15 tras la revisión del testigo.

## Por qué sirve

Compara optimización bayesiana y optimizadores clásicos con presupuestos iguales, desde dos parámetros y sin ruido. Ese es el tipo de problema que plantea una verosimilitud determinista, aunque las funciones de prueba no son modelos epidémicos.
