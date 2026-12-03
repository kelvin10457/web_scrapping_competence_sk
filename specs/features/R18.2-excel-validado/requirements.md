# R18.2 — Excel publicados con formato y validación de datos

> Roadmap: [R18.2](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
La gente completa los Excel publicados a mano (ej.: filas de Optiline, Ignis e InVita agregadas a `Skretting.xlsx`). Esas filas traían `etapa_skt` incoherente con el tamaño (Optiline 1,6 → Grower; Ignis/InVita con larva → Nursery) y tamaño con coma. El usuario no quiere un proceso aparte: los libros deben salir con formato y con validación de datos de Excel que impida escribir valores inválidos. Todos los libros salen de `powerbi._escribir_xlsx` (cierre de Ecuador y `data/powerbi/<pais>/`).

## Requisitos
- **REQ-1 (formato):** la hoja `datos` sale con encabezado en negrita y con relleno, panel fijo en `A2`, autofiltro sobre el encabezado y anchos de columna según su contenido. Los datos y el contrato de Power BI no cambian (`tests/test_powerbi_contrato.py`).
- **REQ-2 (validación, modo «Detener», filas 2 a 5000):**
  - `pais`: lista de los seis países.
  - `tipo_presentacion`: lista `schema.TIPO_PRESENTACION_OFICIAL`.
  - `es_producto_de_salud` y `etapa_*`: valor lógico (VERDADERO/FALSO).
  - `proteina_pct`: decimal entre 0 y 100.
  - `particula_min_mm`: decimal entre 0 y 30.
  - `particula_max_mm`: entre 0 y 30, y mayor o igual al mínimo.
  - `tamano_pellet_mm`: sin coma decimal; la columna tiene formato de texto.
  - `fuente_url`: sin regla.
- **REQ-3 (`etapa_skt`):** fórmula coherente con la regla de `schema.etapa_skt_from_row`. Si `etapa_larva` es VERDADERO, la etapa es Hatchery. Si no, Hatchery queda permitida (división de larvicultura). Con `particula_min_mm` vacío vale Nursery, Pre Grower o Grower. Con tamaño: <1.6 Nursery, =1.6 Pre Grower, >1.6 Grower. Rechaza las filas 5, 9 y 10 que cargó el usuario y acepta la 4.
- **REQ-4 (ayuda):** cada columna muestra al seleccionarla un mensaje de entrada que explica qué va (en `fuente_url`: URL o cómo se conoció, por ejemplo «visto en finca»).
- **REQ-5 (republicación):** los 12 libros del cierre de Ecuador y los de `data/powerbi/` de los demás países se republican con formato, con los mismos datos. Todas las filas publicadas cumplen las reglas, salvo las 20 que ya traían un `tipo_presentacion` fuera de la lista oficial (pendiente aparte).

## Fuera de alcance
- Leer de vuelta lo que la gente carga (las filas a mano no entran al pipeline; republicar las sobrescribe).
- Normalizar los 20 `tipo_presentacion` fuera de la lista (Micropellet, Migaja, Microesferizado, Hojuela): va a `specs/revision_pendiente.md`.

## Restricciones de la constitución que más pesan acá
- El esquema y los tipos de columna del Excel de Power BI no cambian.
- La regla de `etapa_skt` es la de `tech-stack.md`; la fórmula la replica, no la redefine.
