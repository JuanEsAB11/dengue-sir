# mordecai2017detecting

**Referencia.** Mordecai, E. A., Cohen, J. M., Evans, M. V., Gudapati, P., Johnson, L. R., Lippi, C. A., Miazgowicz, K., Murdock, C. C., Rohr, J. R., Ryan, S. J., Savage, V., Shocket, M. S., Stewart Ibarra, A., Thomas, M. B., y Weikel, D. P. (2017). Detecting the impact of temperature on transmission of Zika, dengue, and chikungunya using mechanistic models. *PLoS Neglected Tropical Diseases*, 11(4), e0005568.

- DOI: 10.1371/journal.pntd.0005568
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC5423694 (2026-12-15)
- Tipo: artículo de revista. **Tiene una corrección publicada en 2022** (10.1371/journal.pntd.0010514): cambia el suplemento S1, no el texto principal ni las temperaturas de esta ficha. Usar la versión corregida.
- **Qué se verificó:** texto en HTML, salvo el último tramo de la página y los suplementos, leído mediante el extracto automático de la herramienta. Las temperaturas óptima y límite se devolvieron como cita literal. La ecuación de R₀ y las dos funciones salieron con símbolos dañados. El 2026-12-16 se cotejaron con el PDF todas las temperaturas de esta ficha (p. 3) y la ecuación de R₀ (p. 10): coinciden. Faltan las dos funciones y los suplementos.

## Resumen propio

- **Pregunta:** entre qué temperaturas pueden transmitir zika, dengue y chikunguña los mosquitos *Aedes aegypti* y *Aedes albopictus*, y dónde está el máximo.
- **Región y periodo:** América. Los casos de dengue van de finales de 2013 a finales de 2015.
- **Datos:** experimentos de laboratorio sobre el mosquito y el virus. Para validar, casos semanales por país de la OPS y, en zika, datos que incluyen Colombia, agregados por país.
- **Modelo:** fórmula de R₀ con los parámetros del mosquito dependientes de la temperatura. No simula una curva epidémica.
- **Estimación:** bayesiana por muestreo (MCMC, con JAGS) para cada curva térmica. La comparación con casos usa modelos lineales generalizados.
- **Altitud o temperatura:** la temperatura es la variable central. La altitud no aparece en lo leído.
- **Hallazgo principal:** la transmisión por *Aedes aegypti* tiene forma de joroba, con máximo cerca de 29 °C, y se anula en los extremos frío y caliente.

## Datos para las decisiones de la torre

- **Departamentos o lugares:** países de América. Sin departamentos.
- **Rango de altitudes, cortes y justificación:** no los da.
- **Medida de dengue o del vector:** R₀ relativo, reescalado de 0 a 1. No es el R₀ absoluto: sirve para comparar temperaturas, no para leer un valor de umbral.
- **Fórmula de R₀:** R₀(T) = [a²·b·c·exp(−μ/PDR)·EFD·pEA·MDR / (N·r·μ³)]^(1/2). Dependen de la temperatura a (picadura), b y c (probabilidades de infección), μ (mortalidad del adulto), PDR (desarrollo del virus), EFD (huevos por hembra y día), pEA (supervivencia de huevo a adulto) y MDR (desarrollo). N es la densidad de personas y r la recuperación. EFD, pEA y MDR van en el numerador: confirmado por el testigo en la ecuación 1 (2026-12-15).
- **Funciones (T en °C):** Brière, c·T·(T − T0)·(Tm − T)^(1/2); cuadrática, −c·(T − T0)·(T − Tm), con c positiva. T0 y Tm son la temperatura mínima y la máxima. Esta c no es la c de la fórmula de R₀.
- **Parámetros de cada curva y qué función usa cada uno:** no están en el texto principal leído; remite a los suplementos, que no se abrieron. Los valores que Huber et al. (2018) atribuyen a este trabajo están en la ficha `huber2018seasonal`.
- **Unidades de cada parámetro:** el texto leído no las da de forma explícita. Por confirmar en el suplemento.
- **Rango de validez para *Aedes aegypti*, a temperatura constante:** máximo a 29,1 °C (IC 95 %: 28,4 a 29,8); R₀ se anula por debajo de 17,8 °C (14,6 a 21,2) y por encima de 34,6 °C (34,1 a 35,6).
- **Con 8 °C de variación diaria:** máximo a 28,5 °C y límites de 13,5 y 34,2 °C (extracto automático, leído una vez).
- **¿Compara parámetros entre zonas?** No.
- **Periodo:** casos de dengue, de la semana 52 de 2013 a la 47 de 2015.

## Por qué sirve

Es el origen de las curvas térmicas que reutiliza Huber et al. (2018). Da los límites de temperatura con los que se podría juzgar cada piso térmico. El límite frío tiene un intervalo ancho, y esa es la zona que más importa en la montaña.
