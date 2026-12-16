# Datos

**Estado:** los casos de 2007 a 2025 se descargaron el 2026-12-15 y están contados (encargo 05). Lo que no está confirmado dice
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
- **Fecha de descarga:** 2026-12-15, por JuanEs: los de 210 a mano y los de 220 con `scripts/00_descargar.py`. Los 38 archivos tienen el
  mismo tamaño que en el portal.
- **Años publicados:** 2007 a 2025, los dos eventos, un archivo por año y evento (`Datos_2015_210.xlsx`). Leído en el listado del portal
  el 2026-12-15, sin descargar ninguno. En total, cerca de 1,2 GB. Los archivos tienen fecha del 2026-08-07 en el servidor.
- **Qué dice el portal de ellos:** «bases de datos depuradas, nominales y sin datos de identificación personal».
- **Departamento:** Caldas (decisión de JuanEs, 2026-12-15)
- **Archivos descargados:** 38, de `Datos_2007_210.xlsx` a `Datos_2025_220.xlsx`, en `datos/crudos/sivigila/`. Suman 1 755 705 filas

### Códigos de evento del INS

| Código | Evento | ¿Se usa? |
|-|-|-|
| 210 | Dengue | sí |
| 220 | Dengue grave | sí, sumado al 210 y guardado aparte |
| 580 | Mortalidad por dengue | no |

La elección es la decisión 2 de la torre, cerrada por JuanEs el 2026-12-15.

### Licencia o condiciones de uso

**Por confirmar.** La página del buscador no muestra ninguna, y JuanEs tampoco vio ninguna al descargar (2026-12-15). Que no aparezcan no
quiere decir que no existan: antes de publicar hay que preguntarle al INS. Otros autores publicaron registros de Caldas de 2015 a 2024 tomados de este
portal (<https://doi.org/10.17632/7wx8bkpsft.2>), pero eso no prueba cuáles son las condiciones del INS.

**Encontrado el 2026-12-16:** el INS sí publica unas condiciones de uso de su sitio web (INT-D04.0000-002, versión 03, 2021-06-11):
<https://www.ins.gov.co/Transparencia/Documents/POLITICAS%20Y%20CONDICIONES%20DE%20USO%20DEL%20SITIO%20WEB%20DEL%20INS.pdf>.
- Dicen que los usuarios «no se encuentran autorizadas para modificar, copiar, distribuir, divulgar, transmitir, utilizar, reproducir, publicar» la
  información del sitio (4.1), y que incumplirlas obliga a destruir lo descargado (5.1). El permiso se pide a contactenos@ins.gov.co (5.2).
- **Por confirmar:** si se aplican a los microdatos del Portal SIVIGILA, que es otro sitio del INS. El documento no lo nombra.

**Los mismos casos, como datos abiertos (2026-12-16).** El INS los publica ya contados por municipio y semana, sin registros de personas:
<https://www.datos.gov.co/d/4hyg-wa9d> (2007 a 2022, CC BY-SA 4.0) y <https://www.datos.gov.co/d/wns8-p38i> (2022 a 2024, CC BY 4.0). El año 2022 está en
los dos. `scripts/18_datos_abiertos.py` los compara con los nuestros (`resultados/datos_abiertos_comparacion.json`): en las 41 semanas del brote de 2024 son
iguales en las tres zonas. En toda la serie hay un caso de diferencia, y en 2007 a 2011, 2014 y 2015 algunos están en otra semana. No incluyen 2025.

### Diccionario de columnas

Nombres del archivo de 2020, según el paquete `sivirep`
(<https://github.com/epiverse-trace/sivirep/blob/main/R/dengue2020.R>). Los 38 archivos traen las que se usan.

| Columna | Qué significa | ¿Se usa? |
|-|-|-|
| `cod_eve` | código del evento | sí |
| `ano` | año del archivo | sí, para saber qué años están completos |
| `ini_sin` | fecha de inicio de síntomas | sí: da la semana epidemiológica (domingo a sábado) |
| `cod_dpto_o`, `cod_mun_o` | departamento y municipio de ocurrencia | sí |
| `tip_cas` | clasificación inicial: 1 sospechoso, 2 probable, 3 confirmado por laboratorio, 4 por clínica, 5 por nexo epidemiológico | sí |
| `ajuste` | seguimiento y clasificación final: 3 laboratorio, 5 nexo, 6 descartado, D error de digitación | sí |
| `cod_dpto_r`, `cod_mun_r` y `cod_dpto_n`, `cod_mun_n` | residencia y notificación | no |
| `cer_def` | **número del certificado de defunción** | no. JuanEs acepta que esté en el archivo (2026-12-15). El programa no la usa ni la muestra |
| `fecha_nto` y otras | fecha de nacimiento, ocupación, etnia, régimen de salud y más | no |

### Qué casos cuentan (aprobado por JuanEs el 2026-12-15)

Los probables y los confirmados (`tip_cas` 2 a 5), sin los ajustes 6 y D. Es lo que hace el INS: protocolo de vigilancia de dengue
(<https://www.saludcapital.gov.co/CTDLab/Publicaciones/2022/Prot_vigilancia_Dengue.pdf>) e informe de 2023
(<https://www.ins.gov.co/buscador-eventos/Informesdeevento/DENGUE%20INFORME%20DE%20EVENTO%202023.pdf>). El INS quita además los registros de
una misma persona con menos de 30 días de diferencia. Aquí no se puede, porque el archivo no identifica personas.

### Qué se encontró al contar (2026-12-15)

- **Caldas, 2007 a 2025:** 11 319 registros: 10 777 con municipio y 542 con un código terminado en 000, que no lo dice. Esos 542 no se pueden
  asignar a una zona; 523 son de 2007 a 2010.
- **Comparación con los informes anuales del INS** (dengue y dengue grave): 2019, 431 y 5; 2022, 180 y 2; 2024, 2668 en
  total. Son iguales a los conteos. En el PDF de 2024 (anexo 4) las filas salen corridas al copiar el texto: se confirmó contando los otros
  departamentos. En 2016
  el INS da 847 de dengue y los archivos traen menos: 783 entre los dos eventos, sin explicación todavía.
- **2013: la fecha de inicio de síntomas no es creíble.** En 384 de 758 registros la notificación es anterior a los síntomas, y en 291 es de más
  de 30 días después. La columna `semana` sí casa con la notificación (749 de 758).
  **Decisión de JuanEs, 2026-12-15:** solo en 2013 se usa `semana` en lugar de la fecha. Se decidió conociendo los totales por año, pero no las
  curvas ni los brotes.
- **En los otros años** solo un registro, de 2007, tiene la notificación antes de los síntomas. De 2009 a 2025, sin 2013, la columna `semana` es
  la de los síntomas en casi todos. En 2007 y 2008 no casa, y se usa la fecha.

Evidencia: `resultados/calidad_fechas.csv`, de `scripts/01b_revisar_fechas.py`, y la salida de `scripts/01_agregar.py`.

## Población por municipio

- **Fuente:** DANE, proyecciones de población municipal con base en el censo de 2018:
  <https://www.dane.gov.co/index.php/estadisticas-por-tema/demografia-y-poblacion/proyecciones-de-poblacion>
- **Archivos,** que JuanEs guarda en `datos/crudos/municipios/` con su nombre original:
  - 2018 a 2042: <https://www.dane.gov.co/files/censo2018/proyecciones-de-poblacion/Municipal/PPED-AreaMun-2018-2042_VP.xlsx> (3,9 MB)
  - 2005 a 2017: <https://www.dane.gov.co/files/censo2018/proyecciones-de-poblacion/Municipal/DCD-area-proypoblacion-Mun-2005-2017_VP.xlsx> (1,6 MB)
- **Versión:** los dos archivos tienen fecha del 2025-08-08 en el servidor
- **Fecha de descarga:** 2026-12-15, por JuanEs. Tamaños: 1 600 037 y 3 948 350 bytes, iguales a los del servidor
- **Comprobado:** 27 municipios, sin años faltantes, y el total coincide con la suma de cabecera y resto
- **Condiciones de uso:** autorizadas si se cita «Fuente: Departamento Administrativo Nacional de Estadística: www.dane.gov.co»
  (<https://www.dane.gov.co/index.php/en/procedures-and-services/other-services/transparency-and-access-to-public-information/terminos-de-uso>,
  leído el 2026-12-16)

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
4. Descargar los archivos (Excel) y guardarlos en
   `datos/crudos/sivigila/` con su nombre original, sin abrirlos para editarlos.
5. Leer las condiciones de uso del portal y anotarlas en «Licencia o condiciones de uso».
6. Anotar en este archivo la fecha de descarga, y el nombre y tamaño de cada archivo.
7. Repetir los pasos 4 a 6 con los archivos de población y altitud, cuando la fuente esté confirmada.
8. Correr `git status` y comprobar que no aparece nada de `datos/`.
