# Reporte del encargo 06 · El ajuste
Estado: parte A hecha, en la parada 1. El programa no se ha corrido con los casos reales.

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
