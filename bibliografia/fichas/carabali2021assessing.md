# carabali2021assessing

**Referencia.** Carabali, M., Jaramillo-Ramirez, G. I., Rivera, V. A., Mina Possu, N.-J., Restrepo, B. N., y Zinszer, K. (2021). Assessing the reporting of Dengue, Chikungunya and Zika to the National Surveillance System in Colombia from 2014-2017: A Capture-recapture analysis accounting for misclassification of arboviral diagnostics. *PLoS Neglected Tropical Diseases*, 15(2), e0009014.

- DOI: 10.1371/journal.pntd.0009014
- Enlace abierto: https://pmc.ncbi.nlm.nih.gov/articles/PMC7888590/ (2026-12-15)
- Tipo: artículo de revista.
- **Qué se verificó:** texto en HTML, salvo el último tramo de la página (unos 39 000 de 139 000 caracteres), los apéndices y las figuras, leído mediante el extracto automático de la herramienta.

## Resumen propio

- **Pregunta:** qué parte de los casos de dengue, chikunguña y zika atendidos en centros de salud llega al SIVIGILA.
- **Región y periodo:** Cali, Medellín y Villavicencio, de 2014 a 2017.
- **Datos:** registros de centros de salud cruzados con las notificaciones al SIVIGILA.
- **Modelo:** sin modelo de transmisión. Captura y recaptura: compara dos listas para calcular cuántos casos faltan en ambas. Además, regresión de Poisson y una corrección por diagnósticos equivocados.
- **Altitud o temperatura:** la altitud no se menciona en lo leído.
- **Hallazgo principal:** se notifica una parte pequeña, distinta en cada ciudad y en cada año. En Cali y Medellín el año con más notificación fue 2016, epidémico; en Villavicencio no.

## Datos para las decisiones de la torre

- **Fracción notificada, las tres enfermedades juntas y sin ajustar:** Cali 11,5 %, Medellín 14,7 %, Villavicencio 5,3 %.
- **Probabilidad de notificar dengue, ajustada por regresión:** Cali 21,9 % (IC 95 %: 21,3 a 22,4), Medellín 47,6 % (46,1 a 49,2), Villavicencio 21,9 % (19,6 a 24,3).
- **Factor de multiplicación del dengue, sin ajustar:** Cali 2,5, Medellín 5,9, Villavicencio 2,03.
- **¿Es constante en el tiempo?** No. En 2016 fue cerca del doble en Cali y Medellín. Los autores lo atribuyen en parte al aumento real de casos y en parte a la alarma por el zika.
En Villavicencio, en 2016 se notificó menos que en 2014 (razón de 0,81, tabla 3).
- **¿Cambia según el centro de salud?** Mucho. En Cali, la probabilidad de notificar dengue fue 70,1 % en la institución subsidiada y 20,7 % en la contributiva.
- **¿Cambia con la edad?** Sí: en las tres ciudades se notificó más a los adultos que a los menores.
- **Qué cuenta como caso:** solo personas diagnosticadas en un centro de salud. No incluye infecciones sin síntomas ni a quien no consultó, así que no es la fracción de *contagios* que se notifica.
- **Distribución de los casos, N, condiciones iniciales, identificabilidad, optimizador e integrador:** no aplica; no hay modelo epidémico.

## Dudas

- **Las cifras de dengue no cuadran entre sí a simple vista.** Un factor de 2,5 equivaldría a notificar el 40 %, no el 21,9 %; y uno de 5,9, al 17 %, no al 47,6 %. El testigo los reproduce con las tablas 1 y 2 dividiendo cosas distintas según la ciudad (casos de los centros de salud en Cali y Villavicencio, casos del SIVIGILA en Medellín). Es una deducción: no usar los factores hasta aclararlo con el apéndice S3.
- El artículo escribe «4,760/14,734» para Medellín; con el total de la tabla 1 (32 437) sí sale el 14,7 %.
- El texto y la tabla 3 difieren en la razón de 2016 en Cali (2,28 y 2,38), según el extracto automático.

## Por qué sirve

Es la fuente más directa sobre subregistro en el SIVIGILA. Muestra que la fracción notificada cambia entre ciudades, años y centros de salud, lo que podría confundirse con diferencias de transmisión entre zonas de altitud si se supone la misma para todas.
