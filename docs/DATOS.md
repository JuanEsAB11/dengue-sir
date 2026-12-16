# Datos

**Estado: en construcción (encargo 05).** No se ha descargado ningún archivo de casos. Lo que no está confirmado dice
«por confirmar».

> **Advertencia.** Los microdatos del SIVIGILA son registros individuales de salud.
> - Viven solo en `datos/crudos/`, no entran a git y no se comparten.
> - Nadie los edita, y el agente no abre, imprime ni resume sus filas.
> - Los scripts que los lean solo imprimen conteos.
> - El análisis usa tablas agregadas: casos por municipio y semana epidemiológica.
> - Si una tabla trae nombres, documentos, teléfonos o direcciones, el trabajo se detiene y
>   se avisa a JuanEs.

## Casos de dengue

- **Fuente:** Portal SIVIGILA, Instituto Nacional de Salud (INS), buscador de microdatos:
  <https://portalsivigila.ins.gov.co/Paginas/Buscador.aspx>
- **Fecha de descarga:** por confirmar
- **Años:** por confirmar (decisión abierta 3 de la torre)
- **Departamento:** Caldas (decisión de JuanEs, 2026-12-15)
- **Archivos descargados (nombre y tamaño):** por confirmar

### Códigos de evento del INS

| Código | Evento | ¿Se usa? |
|-|-|-|
| 210 | Dengue | sí |
| 220 | Dengue grave | sí, sumado al 210 y guardado aparte |
| 580 | Mortalidad por dengue | no |

La elección es la decisión 2 de la torre, cerrada por JuanEs el 2026-12-15.

### Licencia o condiciones de uso

Por confirmar.

### Diccionario de columnas

Por confirmar. Se llena con los nombres reales del archivo descargado o con el diccionario
oficial, sin suponer ninguno.

| Columna | Qué significa | Tipo | ¿Se usa? |
|-|-|-|-|
| por confirmar | | | |

## Población por municipio

- **Fuente:** DANE, proyecciones de población municipal con base en el censo de 2018:
  <https://www.dane.gov.co/index.php/estadisticas-por-tema/demografia-y-poblacion/proyecciones-de-poblacion>
- **Archivos,** que JuanEs guarda en `datos/crudos/municipios/` con su nombre original:
  - 2018 a 2042: <https://www.dane.gov.co/files/censo2018/proyecciones-de-poblacion/Municipal/PPED-AreaMun-2018-2042_VP.xlsx> (3,9 MB)
  - 2005 a 2017: <https://www.dane.gov.co/files/censo2018/proyecciones-de-poblacion/Municipal/DCD-area-proypoblacion-Mun-2005-2017_VP.xlsx> (1,6 MB)
- **Versión:** los dos archivos tienen fecha del 2025-08-08 en el servidor
- **Fecha de descarga:** 2026-12-15, por JuanEs. Tamaños: 1 600 037 y 3 948 350 bytes, iguales a los del servidor
- **Comprobado:** 27 municipios, sin años faltantes, y el total coincide con la suma de cabecera y resto
- **Licencia o condiciones de uso:** por confirmar

## Altitud por municipio

- **No se encontró una tabla oficial** con la altitud de las 27 cabeceras. Se lee en un modelo de elevación, en las coordenadas
  oficiales de cada cabecera, con `scripts/02_altitud.py`. Resultado: `resultados/altitud_municipios.csv`.
- **Coordenadas y códigos:** DIVIPOLA, DANE, <https://www.datos.gov.co/d/gdxc-w37w>, licencia CC BY-SA 4.0.
- **Altitud:** Copernicus DEM GLO-90, con Open-Meteo (<https://open-meteo.com/en/docs/elevation-api>); pide dar crédito a
  Copernicus y a Open-Meteo.
- **Contraste:** SRTM y ASTER de 30 m, con Open Topo Data (<https://www.opentopodata.org/>).
- **Contraste con fichas de la Gobernación de Caldas (2014):** Viterbo, 998 m; Neira, 1970; Villamaría, 1920; Pensilvania, 2050 o 2100;
  Manizales, 2150. Las cinco quedan en la misma zona que con el modelo. Las otras no se cotejaron.

## Temperatura

- **Fuente:** IDEAM, normales climatológicas 1991-2020, <https://www.datos.gov.co/d/nsz2-kzcq>, licencia CC BY-SA 4.0.
- **Cómo se usa:** pocas cabeceras tienen estación, así que se estima con una recta temperatura-altitud de las estaciones cercanas
  (`resultados/temperatura_altitud.json`).

## Cómo bajar los datos

Estos pasos los hace JuanEs a mano. Los nombres de los filtros y botones del portal están por
confirmar: se anotan aquí durante la primera descarga.

1. Tener escrita la regla para elegir el brote (decisión 3 de la torre) y el rango de años que se descarga.
2. Abrir el buscador del Portal SIVIGILA en el enlace de arriba.
3. Buscar cada código de evento escogido, en cada año escogido.
4. Descargar los archivos (Excel, según el encargo; por confirmar) y guardarlos en
   `datos/crudos/` con su nombre original, sin abrirlos para editarlos.
5. Leer las condiciones de uso del portal y anotarlas en «Licencia o condiciones de uso».
6. Anotar en este archivo la fecha de descarga, y el nombre y tamaño de cada archivo.
7. Repetir los pasos 4 a 6 con los archivos de población y altitud, cuando la fuente esté confirmada.
8. Correr `git status` y comprobar que no aparece nada de `datos/`.
