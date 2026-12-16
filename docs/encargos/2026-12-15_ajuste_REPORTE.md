# Reporte del encargo 06 · El ajuste
Estado: partes A, B y C hechas, en la parada 3. Falta la revisión del testigo.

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
- **Las diferencias falsas de Rₑ(0) pasan del 10 % solo si en la zona media pasan 40 días entre contagios** (2 de los 3 casos con 40 días e igual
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
brotes simulados de una ola. Los números se fijaron antes del ajuste real. No decide si el ajuste es válido: si es alta, se dice junto al
resultado que el modelo no sigue la forma del brote.

## Diferencia entre las pruebas y el ajuste real
Las simulaciones usan 10 arranques para ahorrar tiempo, y el ajuste real 50. En un piloto de 96 simulaciones las decisiones fueron las mismas.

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
- **Media:** los casos van 8 semanas por encima de la curva, 14 por debajo, 10 por encima y 7 por debajo. El modelo pone el máximo el 30 de
  junio, una semana después del valle entre los dos picos (47 casos por semana).
- **Baja:** la curva empieza en 5,9 casos por semana y los casos, en 2 o 3. Luego suben mucho más rápido que la curva.

La velocidad estimada no es la que se ve al comienzo. Cuenta simple, **no prevista en el encargo y hecha después de ver el resultado**: de las
primeras 4 semanas a las 4 siguientes, los casos pasan de 74 a 220 en la media (3 veces) y de 11 a 44 en la baja (4 veces). Con números tan
pequeños no prueba nada, pero no apoya que la zona media creciera más rápido.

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
- **Poisson no sirve para la zona media:** solo el 56 % de las semanas cae en su rango.

### R₀ si una parte de la población ya era inmune (escenarios, no estimaciones)
| Inmunidad previa | Zona media | Zona baja |
|-|-|-|
| 0 % | 1,58 (1,34 a 1,97) | 1,19 (1,07 a 1,33) |
| 30 % | 2,25 (1,92 a 2,81) | 1,70 (1,53 a 1,90) |
| 50 % | 3,15 (2,68 a 3,94) | 2,38 (2,15 a 2,66) |

## Conclusión del encargo
Con el corte fijado de antemano, la regla declara que el brote creció más rápido en la zona media. Esa diferencia **no es firme**, porque desaparece
con el corte del 30 %, y **el SIR de una sola ola no sigue la forma del brote en ninguna zona**. Con estos datos y este modelo no se puede afirmar
que la transmisión del dengue fuera distinta entre las zonas baja y media de Caldas en 2024. Tampoco que fuera igual.
