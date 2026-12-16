# Reporte del encargo 06 · El ajuste
Estado: partes A, B y C hechas, revisadas por el testigo y corregidas.

## Parte A · Pruebas con casos simulados (`scripts/14_prueba_ajuste.py`, `resultados/simulado/13_*`)
### Las cuentas
Las 10 comprobaciones pasan: verosimilitud de scipy con la población real, intervalos de los programas 07 y 08, otro optimizador, Poisson,
gradientes, la tabla de la regla, y una corrida completa con archivos inventados, dos veces igual.

### Brotes del tamaño del real: 1971 casos en la zona media y 358 en la baja
3600 pares; la regla aceptó 3563 y todos convergen.

| Criterio | Se pedía | Rₑ(0) | Velocidad |
|-|-|-|-|
| El intervalo contiene el valor verdadero, en conjunto | al menos 90 % | media 97,1 %, baja 99,4 % | media 93,7 %, baja 94,6 % |
| Diferencia falsa, peor caso | máximo 10 % | **16 %** | 5 % |
| Diferencia al revés, peor caso | máximo 5 % | 0 % | 0 % |

- **No se cumple en todos los casos.** En 7 de 36 algún intervalo acierta entre 86 y 89 %.
- **En estas pruebas, las diferencias falsas de Rₑ(0) pasan del 10 % solo si en la zona media pasan 40 días entre contagios** (2 de los 3 casos con 40 días e igual
  Rₑ(0)). Con 23 y 30 días son de 0 a 2 %. Ya se había visto en el encargo 05.

### La prueba «90 % de las semanas dentro del rango» casi no descarta nada
100 series por caso. «Dos picos» son dos olas iguales de un SIR separadas 18 semanas, parecido a lo de 2024 en la zona media.

| Brote simulado | La prueba lo acepta | Residuos seguidos hacia el mismo lado |
|-|-|-|
| Una ola (sí es un SIR) | 100 % | alto en 5 a 8 % |
| Dos picos, 10 semanas | 100 % | alto en 18 a 49 % |
| Dos picos, 18 semanas | **100 %** | alto en 49 a 100 % |

k crece y ensancha el rango hasta cubrir los dos picos. **Pasar esa prueba no demuestra que el modelo describa el brote.** La regla no se cambia.

### Dato adicional que se reportará
La autocorrelación de los residuos. Se llama alta si pasa de **0,174 en la zona media o 0,158 en la baja**, que es lo que supera el 5 % de los
brotes simulados de una ola. Los números se fijaron antes del ajuste real, pero después de ver las curvas de casos. No decide si el ajuste es válido: si es alta, se dice junto al
resultado que el modelo no sigue la forma del brote.

## Diferencia entre las pruebas y el ajuste real
Las simulaciones usan 10 arranques para ahorrar tiempo, y el ajuste real 50. En un piloto de 96 simulaciones las decisiones fueron las
mismas (archivos en `_papelera/encargo06_piloto/`, fuera de git). El testigo lo repitió con 108 pares y obtuvo lo mismo.

## Parte B · El ajuste real (`resultados/ajuste_2024.json`, `comparacion_2024.json`, `ajuste_2024.png`)
Se corrió una vez después del commit df61b3c. Una segunda corrida en una carpeta temporal da archivos idénticos.

### Parámetros, con su intervalo del 95 %
| | Zona media | Zona baja |
|-|-|-|
| Rₑ(0) | 1,58 (1,34 a 1,97) | 1,19 (1,07 a 1,33) |
| Velocidad r, por semana | 0,153 (0,124 a 0,181) | 0,077 (0,031 a 0,116) |
| Días entre contagios (dependen de la información previa) | 26,5 | 17,4 |
| Fracción efectiva ρ | 0,0077 | 0,0126 |
| k | 0,091 | 0,057 |
| Arranques que coinciden, de 50 | 49 | 50 |
| Semanas dentro del rango | 92,7 % | 97,6 % |
| **Autocorrelación de los residuos (límite)** | **0,619** (0,174) | **0,451** (0,158) |

### Lo que dice la regla
Los dos ajustes son válidos. Igualar la velocidad sube Q en 9,64 (límite 6,63), e igualar Rₑ(0), en 8,32 (límite 3,84). Frase de la regla: «El
brote creció más rápido en la zona media, y la diferencia se mantiene al incluir la duda sobre γ».

### Por qué ese resultado no es confiable
**El modelo no sigue la forma del brote en ninguna zona.** La autocorrelación supera el límite, y también el valor más alto de los 3563 pares
simulados de una sola ola (0,461 en la media y 0,421 en la baja).
- **Media:** los casos van 2 semanas por debajo de la curva, unas 8 por encima, 14 por debajo, 10 por encima y 7 por debajo. Suavizados, tienen un
  valle la semana del 2 de junio, y el modelo pone el máximo el 30 de junio.
- **Baja:** la curva empieza en 5,9 casos por semana y los casos, en 2 o 3. Luego suben mucho más rápido que la curva.

La primera versión de este reporte comparaba aquí el crecimiento de las primeras semanas. Se quitó: de 4 en 4 semanas crece más la zona baja y de
6 en 6, la media, así que no apoya nada.

Los intervalos suponen que el modelo es correcto, así que son más estrechos de lo que deberían.

## Parte C · Comprobaciones de apoyo (`resultados/apoyo_2024.csv`, `r0_escenarios_2024.csv`)
Se corrieron con el programa del commit df61b3c, sin cambios. Dos corridas dan archivos idénticos. Todos los ajustes convergen.

| Variante | Rₑ(0) media | Rₑ(0) baja | Sube Q por Rₑ(0) (límite 3,84) | r media | r baja | Sube Q por r (límite 6,63) |
|-|-|-|-|-|-|-|
| Principal, corte en el 20 % | 1,58 | 1,19 | 8,32 | 0,153 | 0,077 | 9,64 |
| Corte en el 10 % (2023-12-17 a 2025-05-04) | 1,97 | 1,05 | 50,70 | 0,168 | 0,022 | 95,40 |
| **Corte en el 30 %** (2024-03-10 a 2024-11-10) | 1,48 | 1,26 | **2,45** | 0,121 | 0,106 | **0,34** |
| Poisson | 1,42 | 1,20 | 4,56 | 0,131 | 0,079 | 8,96 |
| γ común, 12 días | 1,25 | 1,12 | 9,12 | | | |
| γ común, 17,3 días | 1,36 | 1,19 | 8,71 | | | |
| γ común, 23 días | 1,50 | 1,27 | 8,30 | | | |
| γ común, 30 días | 1,66 | 1,37 | 7,90 | | | |

- **La diferencia no es firme.** La regla (sección 5) pide que se mantenga con los cortes del 10 % y del 30 %. Con el del 30 % no hay diferencia en
  ninguna de las dos cantidades. La zona media queda por encima en todas las variantes, pero eso no basta.
- **Depende mucho del corte.** La velocidad de la zona baja va de 0,022 a 0,106 por semana según las fechas.
- **El mismo γ en las dos zonas no la borra.** El orden solo se invertiría si el tiempo entre contagios de la zona baja fuera de 1,8 a 2 veces el de
  la media. Se espera lo contrario, porque la baja es más cálida.
- **Poisson no sirve para la zona media:** solo el 56 % de las semanas cae en su rango. Su diferencia no cuenta como apoyo.

### R₀ si una parte de la población ya era inmune (escenarios, no estimaciones)
| Inmunidad previa | Zona media | Zona baja |
|-|-|-|
| 0 % | 1,58 (1,34 a 1,97) | 1,19 (1,07 a 1,33) |
| 30 % | 2,25 (1,92 a 2,81) | 1,70 (1,53 a 1,90) |
| 50 % | 3,15 (2,68 a 3,94) | 2,38 (2,15 a 2,66) |

## Revisión del testigo
Informe: `docs/encargos/2026-12-15_ajuste_TESTIGO.md`. Veredicto: la conclusión se sostiene, con correcciones. Rehízo los ajustes con código propio y
obtuvo lo mismo. Sus cuatro hallazgos medios se repitieron con `scripts/15_revision_testigo.py`, **hecho después de ver el resultado**.

### La diferencia depende de las últimas semanas (`resultados/revision_2024.csv`)
| Semanas usadas | Sube Q por Rₑ(0) (límite 3,84) | Sube Q por r (límite 6,63) | r baja |
|-|-|-|-|
| Todas | 8,32 | 9,64 | 0,077 |
| Sin la primera | 7,82 | 8,38 | 0,067 |
| **Sin la última** | 6,21 | **5,82** | 0,093 |
| Sin las 3 últimas | **3,80** | 1,46 | 0,109 |
| Sin las 4 últimas | 3,20 | 0,76 | 0,114 |

Basta quitar la última semana para que la velocidad deje de ser «diferencia» y quede en «indicio». Al final la zona baja tiene 6, 5, 9 y 11 casos por
semana: parece empezar la ola siguiente, que el SIR de una ola no puede seguir.

### El corte del 10 % no es un apoyo real
En la zona baja esa ventana junta tres subidas, con máximos suavizados de 10,8, 14,4 y 9,6 casos por semana. De sus 577 casos, 219 están fuera del
brote elegido.

### Las pruebas favorecían a la zona baja (`resultados/simulado/15_tiempos_resumen.csv`)
Siempre usaban 17,3 días, el centro de su información previa. Con Rₑ(0) igual en las dos zonas y 200 pares por caso:

| Días entre contagios, media y baja | Rₑ(0) baja acierta | Diferencia falsa de Rₑ(0) |
|-|-|-|
| 23, 30 o 40 y 17,3 | 100 % | 3, 0 y 14 % |
| 23 y 23 | 78 % | **42 %** |
| 40 y 13 | 65 % | **80 %** |
| Las otras cuatro combinaciones con 13 o 23 | 72 a 77 % | 0 a 7 % |

**Rₑ(0) solo es confiable si el tiempo entre contagios está cerca del centro de los rangos.** La velocidad no tiene ese problema: su intervalo acierta
del 90 al 97 % en todos los casos. El testigo obtuvo de 20 a 23 % para el caso de 23 y 23 días, con otro diseño de simulación.

### La regla puede fallar si el brote tiene varias olas (`resultados/simulado/15_olas_resumen.csv`)
Con zonas que transmiten igual, dos olas en la media y una en la baja (o dos más juntas), la regla declara distinta velocidad en el 100 % y el 93 % de los
pares, con casi todos los ajustes «válidos». Ahí sale más rápida la baja, al revés que en 2024. No explica el resultado real, pero muestra que una
diferencia de velocidad no es creíble si el modelo no sigue la forma del brote.

## Conclusión del encargo
**Lo que dice la regla:** con el corte del 20 %, el brote creció más rápido en la zona media, y Rₑ(0) también es distinto. La diferencia **no es firme**,
porque desaparece con el corte del 30 %.

**La conclusión, aprobada por JuanEs el 2026-12-16:** con estos datos y este modelo no se puede afirmar que la transmisión del dengue fuera distinta
entre las zonas baja y media de Caldas en 2024. Tampoco que fuera igual. La apoyan, además de la regla, que el SIR de una sola ola no sigue la forma
del brote y que la diferencia depende de las últimas semanas.

## Qué más debe decir el manuscrito
Además de la lista del encargo:
- La diferencia depende de las últimas semanas, y «no firme» no quiere decir «iguales».
- La prueba del 90 % de las semanas acepta ajustes con mala forma.
- Los límites de la autocorrelación se fijaron antes del ajuste, pero después de ver las curvas.
- El intervalo de Rₑ(0) depende de que el tiempo entre contagios esté cerca del centro de la información previa.
- Si nadie era inmune, el modelo implica unos 255 000 contagios en la zona media (59 % de la población) y 28 000 en la baja (28 %).
- Con un brote y dos zonas no se puede atribuir nada a la altitud.
