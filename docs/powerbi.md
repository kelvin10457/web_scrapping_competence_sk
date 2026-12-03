# Power BI: cómo unir los Excel de competencia

Los libros del **catálogo comercial de Ecuador** (`data/cierres/ecuador/`) tienen 16 columnas. La carga del 1 de diciembre reemplaza a la de 666 filas: usa únicamente nuestro scraping y la hoja `REPORTE DE COMPETENCIA` (antes `reporte_viejo`) del pasante. Desde R18.1 incluye `Skretting.xlsx`: los 29 SKUs de Skretting que el pasante usó como referencia en «Cuadro competidores Tabla», para comparar contra la competencia. Los de **Honduras, México, Nicaragua y Panamá** (`data/powerbi/<pais>/`) tienen las mismas 16 más `fuente_url`, de tipo texto.

## 1. Cargar Ecuador o combinar países

1. **Sólo Ecuador:** en Power BI Desktop, **Obtener datos → Carpeta → `data/cierres/ecuador/` → Combinar**, seleccionar la hoja `datos`. Si ya usabas esta carpeta, pulsa **Actualizar**. Si el paso «Archivo de ejemplo» apunta a `Skretting.xlsx`, selecciona `HAID.xlsx` en su lugar. El control de carga es **12 libros, 323 filas** (R18.1). Desde R18.2 los libros traen validación de datos: si alguien completa filas a mano, Excel rechaza valores inválidos y muestra qué va en cada columna. Ojo: republicar regenera los libros y borra lo que se cargó a mano en ellos. Las filas propias de Skretting se cargan en `data/fuentes/ecuador/Skretting_manual.xlsx` (mismo formato y validación) y entran a `Skretting.xlsx` al publicar. Control de carga desde R18.3: **12 libros, 332 filas**.
2. **Informe regional:** crear otra consulta de carpeta sobre `data/powerbi/`. Elegir **Transformar datos** y, **antes de combinar los archivos**, filtrar `Folder Path` (Ruta de carpeta) para excluir la subcarpeta `ecuador` y filtrar la extensión `.xlsx`. Combinar usando `datos` de un libro actualizable como muestra. Si se reutiliza una consulta antigua, comprobar que el paso de expansión incluya `fuente_url` y asignarle tipo **Texto**. Dejar en ambas consultas sólo las columnas de la hoja (quitar `Source.Name` si el asistente lo agregó).
3. Nombrar las consultas `Ecuador` y `Actualizables`. En Power Query, **Inicio → Anexar consultas como nuevas** equivale a esta expresión M: `Table.Combine({Ecuador, Actualizables})`. [Table.Combine](https://learn.microsoft.com/es-es/powerquery-m/table-combine) alinea por **nombre** y rellena las columnas ausentes con `null` en la tabla resultante.
4. **Control:** la tabla anexada tiene 17 columnas y tantas filas como la suma de las dos consultas. Al filtrar `pais = ecuador` deben quedar **332 filas**, todas con `fuente_url = null`. Al filtrar otro país, cada enlace o vacío debe coincidir con su fila en `Actualizables`.

**Trazabilidad y reconstrucción.** `data/cierres/evidencia_ecuador/origenes.csv` indica por libro y fila de Excel qué CSV y URL, o qué fila del pasante, respalda el dato. Para reconstruir tras actualizar los CSV, usar `.venv/bin/python src/ecuador_comercial.py --pasante <ruta-al-excel-original>`. La carpeta regional regenerable incluye otras cargas manuales y no sustituye a este cierre.

No apuntar la consulta a toda `data/`: contiene otras versiones, libros maestros o copias de trabajo. El filtro `--pais` del pipeline actual limita el scraping pero no la publicación: `build_master()` vuelve a llamar a `powerbi.escribir_todo()`, que recorre todos los países y elimina libros obsoletos dentro de `data/powerbi/`. Por eso el cierre definitivo **no** debe colocarse allí.

## 1b. Desde OneDrive (una sola carpeta)

Para compartir el informe, copiar a OneDrive una carpeta por país:

| En OneDrive | Copiar desde el repo |
|---|---|
| `competencia/ecuador/` | `data/cierres/ecuador/` (12 libros, incluye `Skretting.xlsx`) |
| `competencia/<pais>/` (honduras, mexico, nicaragua, panama, peru) | `data/powerbi/<pais>/` |

**No copiar** `data/powerbi/ecuador/` (es la salida intermedia, sin Skretting, y duplicaría Ecuador) ni `data/fuentes/ecuador/Skretting_manual.xlsx` (es la fuente de carga; ya entra a `Skretting.xlsx` al publicar y duplicaría sus filas).

En Power BI basta **una** consulta: **Obtener datos → Carpeta (SharePoint/OneDrive) → `competencia/` → Combinar**, hoja `datos`. Como archivo de ejemplo elegir un libro de un país con `fuente_url` (por ejemplo, uno de `mexico/`); si el ejemplo es de Ecuador, la columna `fuente_url` se pierde al expandir. Control: 39 libros, 17 columnas, `pais = ecuador` → 332 filas con `fuente_url` vacía.

Cada vez que se republica (`src/ecuador_comercial.py` o el pipeline) hay que volver a copiar las carpetas que cambiaron y pulsar **Actualizar**. Lo que se escriba a mano en las copias de OneDrive no vuelve al repo.

## 2. Graficar por etapa (despivotar las `etapa_*`)

Las 5 columnas de etapa son booleanas: un producto puede estar en más de una. Para graficar por etapa, despivotar las columnas `etapa_*` (`etapa_reproductores` … `etapa_engorde`) y filtrar solo las filas `true`:

1. Seleccionar `pais`, `empresa`, `nombre_producto` y las `etapa_*`.
2. **Transformar → Anular dinámica de otras columnas** (dejar `pais`, `empresa`, `nombre_producto` como fijas).
3. Filtrar `Valor` = `true` y renombrar `Atributo` a `etapa`.

**Advertencia:** un producto con varias etapas se cuenta una vez en cada una. Sumar por etapa no da el total de productos; para contar productos usar `nombre_producto` distinct sobre la tabla sin despivotar.

## 3. Notas

- Vacío significa que la fuente no lo dice. No es `false`.
- `etapa_skt` (`Hatchery`, `Nursery`, `Pre Grower`, `Grower`) es una sola columna y no se despivota.
