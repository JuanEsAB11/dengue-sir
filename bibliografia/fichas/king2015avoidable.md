# king2015avoidable

**Referencia.** King, A. A., Domenech de Cellès, M., Magpantay, F. M. G., y Rohani, P. (2015). Avoidable errors in the modelling of outbreaks of emerging pathogens, with special reference to Ebola. *Proceedings of the Royal Society B: Biological Sciences*, 282(1806), 20150347.

- DOI: 10.1098/rspb.2015.0347
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC4426634/ (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto en HTML, leído mediante el extracto automático de la herramienta. Las ecuaciones del modelo son imágenes y no se leyeron. Tampoco el suplemento ni las figuras.

## Resumen propio

- **Pregunta:** qué errores se cometen al ajustar modelos sin azar a casos acumulados, y cómo evitarlos.
- **Región y periodo:** Guinea, Liberia y Sierra Leona, brote de ébola de 2014; además, datos simulados.
- **Datos:** casos semanales notificados.
- **Modelo:** SEIR con un periodo de incubación repartido en etapas, en versión con azar y en versión de ecuaciones diferenciales.
- **Ecuaciones:** por confirmar; son imágenes en la página.
- **Estimación:** máxima verosimilitud.
- **Altitud o temperatura:** no.
- **Hallazgo principal:** ajustar a casos acumulados da una seguridad falsa. Intervalos que debían acertar el 99 % de las veces aciertan cerca del 25 %.

## Datos para las decisiones de la torre

- **Distribución de los casos y verosimilitud:** binomial negativa: C(t) ~ NegBin(ρ·H(t), 1/k), con ρ la probabilidad de notificar, H(t) los casos nuevos del periodo y k la dispersión extra. Los casos acumulados violan el supuesto de errores independientes, porque cada total contiene al anterior.
- **Fracción notificada:** ρ está en el modelo. Si se fija o se estima: por confirmar (suplemento, tabla B1).
- **Qué se compara con los casos:** los que pasan de latentes a infecciosos en cada periodo de notificación. Ni los infectados presentes ni el acumulado.
- **Qué es N:** constante. Valor en el suplemento.
- **Condiciones iniciales:** no aparecen en lo leído.
- **Qué no se puede separar:** los autores dicen que dejaron de lado la identificabilidad de parámetros clave, como la proporción sin síntomas y el periodo infeccioso efectivo.
- **Intervalos:** perfiles de verosimilitud sobre R₀, al 99 % en las simulaciones y al 95 % con los datos de ébola.
- **Optimizador:** filtrado iterado con Monte Carlo secuencial para el modelo con azar. Para el de ecuaciones diferenciales no aparece en lo leído.
- **Integrador:** paso fijo de 0,01 semanas en la simulación con azar. Para el de ecuaciones diferenciales no aparece en lo leído.

## Dudas

- **Con casos sin acumular el modelo sin azar también falla:** sus intervalos del 99 % aciertan cerca del 45, 82 y 84 % (k = 0, 0,2 y 0,5; leído en la figura 1d). R₀ sale casi sin sesgo.
- La varianza crece con k: media ρH y varianza ρH + kρ²H²; con k = 0 queda Poisson.
- Revisada por el testigo y corregida el 2026-12-15; fórmulas en `docs/encargos/2026-12-15_bibliografia_TESTIGO_P3.md`.

## Por qué sirve

Da la forma habitual de unir casos notificados, fracción notificada y binomial negativa. Advierte contra los casos acumulados, y prefiere los modelos con azar a los de ecuaciones diferenciales en la mayoría de las situaciones, una limitación que este proyecto tendría que reconocer.
