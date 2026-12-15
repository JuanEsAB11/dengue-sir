# Datos

**Estado: esqueleto.** No se ha descargado ningún archivo. Lo que no está confirmado dice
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

- **Fuente:** DANE, proyecciones de población
- **Archivo exacto y enlace:** por confirmar
- **Fecha de descarga:** por confirmar
- **Años que cubre:** por confirmar
- **Licencia o condiciones de uso:** por confirmar

## Altitud por municipio

- **Fuente y enlace:** por confirmar
- **Fecha de descarga:** por confirmar
- **Qué altitud es (cabecera municipal o promedio del municipio):** por confirmar
- **Licencia o condiciones de uso:** por confirmar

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
