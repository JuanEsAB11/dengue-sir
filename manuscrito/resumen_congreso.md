# Borrador del resumen · V Congreso Colombiano de Estadística

**Estado:** borrador para revisión de JuanEs. No se ha enviado. Vence el 2027-02-05. No enviar hasta tener respuesta del INS sobre el uso de los datos.

**Título:** ¿Cambia la transmisión del dengue con la altitud? Un modelo SIR por máxima verosimilitud en Caldas, Colombia

**Title:** Does dengue transmission change with altitude? A maximum likelihood SIR model in Caldas, Colombia

**Autores:** [nombre completo, y docente si corresponde: por confirmar]

**Afiliación:** Universidad Nacional de Colombia, sede Manizales

**Temática:** Estadística para Ciencias de la Salud

**Palabras clave:** dengue; modelo SIR; máxima verosimilitud; binomial negativa; altitud

## Resumen

<!-- inicio -->
La altitud se asocia con la temperatura, que influye en la transmisión del dengue. Preguntamos si los parámetros de transmisión difieren entre las zonas altitudinales de Caldas, Colombia. Usamos los casos de dengue y dengue grave notificados al SIVIGILA, agregados por semana de inicio de síntomas, y una regla escrita antes de descargarlos que fijó la elección del brote, los criterios de ajuste y la comparación. Se analizó el brote de marzo a diciembre de 2024 en la zona baja (menos de 1000 m; 358 casos) y la media (1000 a 2000 m; 1971 casos). La zona alta no se ajustó porque tuvo pocos casos. En cada zona ajustamos un modelo SIR, integrado con un Runge-Kutta de cuarto orden propio, por máxima verosimilitud con distribución binomial negativa e información previa sobre el tiempo entre contagios. Los intervalos se obtuvieron por perfiles de verosimilitud y se evaluaron con brotes simulados. El número reproductivo efectivo inicial fue 1,58 (IC 95 %: 1,34 a 1,97) en la zona media y 1,19 (1,07 a 1,33) en la baja. Aunque la comparación principal indicó una diferencia, esta desapareció al delimitar el brote con un umbral del 30 % del pico en lugar del 20 %, y dependía de las últimas semanas. Además, los residuos mostraron una autocorrelación alta (0,62 y 0,45): el modelo de una sola ola no reprodujo la forma del brote, aunque los ajustes convergieron y más del 90 % de las semanas quedó dentro del rango esperado. Con estos datos y este modelo no se puede afirmar que la transmisión difiera entre las zonas, ni que sea igual. El trabajo muestra que la convergencia y la cobertura no bastan para validar un modelo epidémico, y el valor de fijar de antemano las comprobaciones de sensibilidad.
<!-- fin -->

## De dónde sale cada cifra
| Cifra | Archivo |
|-|-|
| Fechas del brote, 358 y 1971 casos | `resultados/brotes_candidatos.csv` |
| 1,58 y 1,19 con sus intervalos; 0,62 y 0,45; semanas dentro del rango (93 % y 98 %) | `resultados/ajuste_2024.json` |
| La diferencia y el umbral del 30 % | `resultados/comparacion_2024.json`, `resultados/apoyo_2024.csv` |
| Dependencia de las últimas semanas (análisis posterior a ver el resultado) | `resultados/revision_2024.csv` |

## Por confirmar antes de enviar
- Permiso o condiciones de uso del INS (`manuscrito/mensaje_ins.md`).
- Autores y su orden, y si el docente del curso figura.
- Con los organizadores: si el resumen va también en inglés, la hora de cierre y si puede presentar un estudiante de pregrado.
- El formato final es Times New Roman 12, en Word y en PDF. Se prepara cuando el texto esté aprobado.
