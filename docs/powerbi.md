# Power BI: cómo unir los Excel de competencia

Hay dos orígenes con las mismas 16 columnas (ver `specs/tech-stack.md`): **Ecuador definitivo** en `data/cierres/ecuador/` y los **países actualizables** en `data/powerbi/<pais>/`. El cierre queda fuera de las carpetas que escribe y limpia `pipeline.py`.

## 1. Cargar Ecuador o combinar países

1. **Sólo Ecuador:** en Power BI Desktop, **Obtener datos → Carpeta → `data/cierres/ecuador/` → Combinar**, seleccionar la hoja `datos`. El control de carga es **6 libros, 666 filas**: Agripac 95, BioMar 133, Cargill 99, HAID 88, Nicovita 104 y Skretting 147.
2. **Informe regional:** crear además una consulta de carpeta sobre `data/powerbi/`. Elegir **Transformar datos** y, **antes de combinar los archivos**, filtrar `Folder Path` (Ruta de carpeta) para excluir la subcarpeta `ecuador` y filtrar la extensión `.xlsx`. Combinar usando `datos`. También se puede crear una consulta directamente por país.
3. En Power Query, **Inicio → Anexar consultas como nuevas**: anexar el cierre de Ecuador y los países actualizables. En la tabla final, al filtrar `pais = ecuador` deben seguir apareciendo **666** filas, aunque cambien los datos de otros países.

No apuntar la consulta a toda `data/` ni a `contexto_para_verificar/`: contienen otras versiones, libros maestros o copias de trabajo. El filtro `--pais` del pipeline actual limita el scraping pero no la publicación: `build_master()` vuelve a llamar a `powerbi.escribir_todo()`, que recorre todos los países y elimina libros obsoletos dentro de `data/powerbi/`. Por eso el cierre definitivo **no** debe colocarse allí.

## 2. Graficar por etapa (despivotar las `etapa_*`)

Las 5 columnas de etapa son booleanas: un producto puede estar en más de una. Para graficar por etapa, despivotar las columnas `etapa_*` (`etapa_reproductores` … `etapa_engorde`) y filtrar solo las filas `true`:

1. Seleccionar `pais`, `empresa`, `nombre_producto` y las `etapa_*`.
2. **Transformar → Anular dinámica de otras columnas** (dejar `pais`, `empresa`, `nombre_producto` como fijas).
3. Filtrar `Valor` = `true` y renombrar `Atributo` a `etapa`.

**Advertencia:** un producto con varias etapas se cuenta una vez en cada una. Sumar por etapa no da el total de productos; para contar productos usar `nombre_producto` distinct sobre la tabla sin despivotar.

## 3. Notas

- Vacío significa que la fuente no lo dice. No es `false`.
- `etapa_skt` (`Hatchery`, `Nursery`, `Pre Grower`, `Grower`) es una sola columna y no se despivota.
