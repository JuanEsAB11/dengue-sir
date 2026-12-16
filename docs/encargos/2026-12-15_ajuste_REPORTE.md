# Reporte del encargo 06 · El ajuste
Estado: partes A y B hechas, en la parada 2. Falta la C.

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
