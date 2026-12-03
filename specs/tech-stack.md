# Tech stack

> El mapa del código, los comandos y el procedimiento ante captchas están en `README.md`. Las fuentes de cada país, en `src/paises/<pais>/README.md`.

## Stack

- **Python** con `requests` (siempre a través de `netutil.get()`), `BeautifulSoup` + `lxml`, `pdfplumber` / `PyMuPDF`, `pytesseract` (Tesseract con español; en el `.exe` va empaquetado, ver `src/ocr.py`), `pandas` y `openpyxl`.
- **App de escritorio:** Tkinter (`gui.py`) empaquetada con PyInstaller (`ScraperCompetencia.spec`). **Congelada** desde el 2026-10-29 (ver `decisiones.md`): no se adapta al esquema nuevo.
- **Tests:** `pytest`, con fixtures **reales** (descargados, no armados a mano) en `tests/fixtures/`. Corren sin red.
- **Prohibido:** Playwright o Selenium (rompen el `.exe`), LLM o APIs pagas. Evadir un bloqueo (User-Agent de navegador, huella TLS, otro cliente, proxy, copias públicas) **sí** se permite desde 2026-11-09 (`decisiones.md`, README § Bloqueos).
- **Registros oficiales** (`registros_oficiales.py`, complementarios, nunca crean filas): SENASICA y eaduana (México), MIDA Panamá (R8.9: PDF nacional con tabla y PGA sin bordes, filtrado a camarón explícito o curado y vigente).

## Patrones

- **Una fuente = un módulo `paises/<pais>/<empresa>.py` con `run()`**, que une un `_scraper` (descarga) y un `_parser` (devuelve `list[dict]`). Los parsers no escriben `pais`.
- Una empresa presente en varios países usa un motor en `paises/_compartido/` con `pais_slug`.
- **Cada (país, empresa) corre aislado:** si falla uno, el resto sigue. Si una corrida trae 0 filas, nunca sobrescribe el archivo anterior.
- **El vocabulario se normaliza en el parser**, con funciones de `schema.py` (`normalize_presentacion`, etapas). Lo que no está en el vocabulario se conserva y se reporta en `data/presentaciones_nuevas.csv` y en el resumen final del CLI.
- **Conflictos:** cuando hay varios valores para un mismo campo, `schema.resolver_campo` elige uno con reglas fijas y deja el caso en `_conflictos.csv`.
- **Ritmo:** pausas aleatorias solo para los dominios en `netutil.PACED_HOSTS` (0.5–2.5 s, y 5–12 s cada 6–10 consultas nuevas; la caché no cuenta), más caché de HTML y PDF. Presupuesto: ≤3 min por país en frío (Nicovita Honduras: 61 s). Después de un captcha, solo ese dominio pasa a 6–15 s; después de 2, no se consulta más en la corrida (R6.2).
- **Respaldo ante captcha de Nicovita (R15.1):** la página HTML se pide al lector público `r.jina.ai` (`X-Return-Format: html`, en `PACED_HOSTS`) y la ficha PDF a su copia más reciente en Wayback (`id_`). Se aceptan sólo si son la página de Nicovita o un `%PDF`; si no, sigue el `BlockedError`.

## Esquema

Una fila por **SKU** (un tamaño de pellet concreto) cuando la fuente lo publica. Si no, una fila por producto. Los nombres de columna son **los mismos** en el CSV interno y en el Excel de Power BI.

### Excel para Power BI: `data/powerbi/<pais>/<empresa>.xlsx`

Las primeras 16 columnas son comunes. Ecuador conserva sólo esas 16; `src/ecuador_comercial.py` reconstruye `data/cierres/ecuador/` desde los CSV de fuentes individuales, la hoja `REPORTE DE COMPETENCIA` del pasante (antes `reporte_viejo`, decisión 2026-12-01) y, para `Skretting.xlsx`, las columnas Skretting de «Cuadro competidores Tabla» (R18.1), más las filas propias de Skretting que carga el usuario en `data/fuentes/ecuador/Skretting_manual.xlsx` (R18.3; recalcula partícula y `etapa_skt`, y ante un choque con el pasante gana el usuario). El RSU, los maestros y la carga manual no son entradas. `data/cierres/evidencia_ecuador/origenes.csv` relaciona cada fila con sus fuentes. `data/powerbi/ecuador/` sigue siendo una salida regenerable: se excluye al anexar el cierre y los demás países. La publicación ordinaria no toca los libros del cierre.

| Columna | Tipo | Valores |
|---|---|---|
| `pais` | texto | `ecuador`, `mexico`, `honduras`, `nicaragua`, `panama`, `peru` |
| `empresa` | texto | Marca del fabricante (p. ej. `Cargill` para Aquaxcel) |
| `nombre_producto` | texto | Incluye marca y submarca |
| `es_producto_de_salud` | booleano | Función terapéutica (p. ej. anti-Vibrio), independiente de la etapa |
| `etapa_reproductores` | booleano | Un producto puede tener varias etapas en `true`. Vacío si la fuente no dice nada. Cada parser las marca con `schema.detectar_etapas` (ver regla abajo). Desde R4.10 no hay columna `etapa_competidor`: el Excel manual las puede traer como booleanos o dejarlas vacías |
| `etapa_larva` | booleano | Hatchery, mysis, zoea, nauplio |
| `etapa_post_larva` | booleano | Post larva / PL: fase intermedia entre larva y precría |
| `etapa_precria` | booleano | |
| `etapa_post_transferencia` | booleano | |
| `etapa_engorde` | booleano | |
| `etapa_skt` | texto | `Hatchery`, `Nursery`, `Pre Grower`, `Grower` (ver regla abajo) |
| `tamano_pellet_mm` | texto | Tal cual lo publica la fuente; puede ser un rango (`1.2-1.5`) |
| `particula_min_mm` | número decimal | Extremo inferior del rango; si es un solo valor, ese mismo. Si el tamaño es `<X` (solo máximo publicado, Prilabsa), vacío |
| `particula_max_mm` | número decimal | Extremo superior. Si el tamaño es `>X` (solo mínimo publicado, fichas de Prilabsa en R15.2), vacío |
| `tipo_presentacion` | texto | `Extruido`, `Granulado`, `Líquido`, `Microencapsulado`, `Microextruido`, `Microgranulado`, `Microparticulado`, `Nauplios de artemia`, `Otro`, `Pellet`, `Polvo`, `Quistes de artemia`, `Suspensión`, y desde R18.3 `Micropellet`, `Migaja`, `Microesferizado`, `Hojuela`. Un valor fuera de esta lista **no es un error**: se conserva y se avisa |
| `proteina_pct` | número decimal | Porcentaje tal cual: `35`, `37.5` (no `0.375`). Los parsers lo asignan con `schema.normalize_proteina` (acepta coma decimal; ambiguo o fuera de (1, 100] → vacío) |
| `fuente_url` (sólo Honduras, México, Nicaragua, Panamá y Perú) | texto | Enlace HTTP(S) de la fila original, también en cargas manuales. Celda vacía si no hay enlace. |

Incluye las filas cargadas a mano (`competencia_human.xlsx`) para ese país y empresa.

**Formato y validación (R18.2).** `powerbi._escribir_xlsx` escribe todos los libros (cierre de Ecuador incluido) con encabezado formateado, panel fijo, autofiltro y validación de datos de Excel en modo «Detener» en las filas 2–5000. Las reglas son: listas para `pais` y `tipo_presentacion` (`TIPO_PRESENTACION_OFICIAL`); valor lógico en las booleanas; `proteina_pct` 0–100; partícula 0–30 mm, con máx ≥ mín; `tamano_pellet_mm` sin coma y con formato texto; `etapa_skt` con la misma regla que `etapa_skt_from_row` (espejo en `powerbi.etapa_skt_valida`). `fuente_url` es texto libre. Cada columna tiene un mensaje de ayuda (`powerbi.AYUDA`).

### Columnas solo internas (CSV en `data/processed/<pais>/<empresa>.csv`)

`empaque_kg` y `fecha_extraccion`, además de `_conflictos.csv` y `master.csv` (unión de todo, usada por la GUI y por `merge_human`). En Ecuador, `fuente_url` también queda sólo en los datos internos.

### Regla de las `etapa_*`: `schema.detectar_etapas`

- Solo cuentan los términos de etapa explícitos. Las palabras genéricas ("crecimiento", "inicio") no marcan nada.
- "post larva", "postlarval", "PL" y "PL" + número ("PL10", "PL 4") → `post_larva`, no `larva`.
- "nauplio" no marca `larva` si el mismo texto marca `reproductores`: en una dieta de maduración los nauplios son lo que producen los reproductores, no a quién se alimenta (Revisión Opus: Zeigler Ez-mate y Redi-mate, "producción de nauplios"). Otro término de larva ("larvicultura", "zoea") sí sigue contando.
- "post transferencia", "transición" y "alevinaje" → `post_transferencia`. "transferencia" suelta ("en sistemas de transferencia") no cuenta: es el traslado al final de la precría.
- Un rango entre dos etapas ("X hasta Y", "X hacia Y", "X a Y") marca los extremos y las intermedias del ciclo larva → post_larva → precria → post_transferencia → engorde. "tamaño de mercado", "a mercado", "tamaño/peso de cosecha" y "hasta (la) cosecha" cuentan como engorde. `reproductores` nunca se rellena.
- `schema.columnas_etapa(set)`: las detectadas en `true` y las demás en `false`; con un set vacío, todas quedan vacías.
- `etapa_skt` (R4.10) sale de las `etapa_*`: Hatchery si la etapa más temprana del ciclo es `larva` (o es Larvicultura de Agripac); con tamaño, la banda; sin tamaño, la etapa más temprana con respaldo (`_ETAPA_SKT_RESPALDO`).
- Todos los parsers marcan `_etapas_detectadas` y `pipeline.write_csv` respeta sus `etapa_*` aunque queden vacías. El puente R3.5 (derivar desde `etapa_competidor`) se quitó en R4.10; BioMar (módulo deshabilitado) también marca sus etapas con `detectar_etapas`. Nicovita usa el slug más la descripción del PDF (la web solo si no hay PDF, sin la etiqueta de categoría). HAID usa el slug más la descripción y las recomendaciones de uso del PDF. Aquaxcel Ecuador usa la columna "ETAPA DE USO" de cada SKU (ahí `INICIO` = `precria`); Aquaxcel México, la línea de la tarjeta más su descripción. Agrizon (BioMar) usa el título más los tags, sin el slug; si no nombran etapa, la banda de tamaño de pellet (`etapa_from_tamano`). Agripac usa el título, la descripción, el modo de uso y los ingredientes; si no nombran etapa (todos los Feedpac), la banda de tamaño de pellet. El Pedregal (México) usa el encabezado de sección de la imagen más la línea "Uso:" (OCR) y el `<h1>` en la tabla de migajas; "engorda" → engorde y "preengorda" → post_transferencia. AQUATEC (México) usa solo las INDICACIONES de su ficha ("juveniles hasta 5 g" no nombra etapa: quedan vacías); sus variantes sin ficha no heredan nada. Prilabsa (Ecuador) usa el texto completo de cada ficha del catálogo para todas sus filas (una por tamaño), sin el encabezado de tabla "TAMAÑO DE PARTÍCULAS Y ESTADIO LARVAL"; `empresa` = fabricante (Zeigler, Mackay Marine, Higashimaru), como Nutrimar con Zeigler. Su scraper usa `verify=False` acotado a `nutrimentos.com.mx` (certificado inválido, decisión del usuario). Megasupply (Megalikuid) y la Biomasa de Artemia de Prilabsa (R11.2, Agrizon en español) usan el título, los tags y, en Megalikuid, también la descripción.
- El Pedregal (R7.5): el catálogo está en imágenes y se lee con OCR local (`pytesseract`, mismo setup que HAID); una fila por tamaño publicado. Los fixtures guardan la salida OCR (`*.ocr.txt`), no las imágenes.
- Bernaqua México (R13.1): los PDF comerciales escaneados usan el OCR local compartido. Si sólo una foto pequeña prueba el uso (etiqueta MeM Nature), la transcripción verificada se aplica exclusivamente al producto y al SHA-256 del original; un cambio de imagen deja de acreditar ese uso.
- México R16: Yorba no publica etapas (quedan vacías); Azteca usa `detectar_etapas` sobre cada tarjeta de producto; Megasupply (catálogo de Acuaequipos) usa el texto completo de cada ficha para todas sus filas, como Prilabsa; AlgaMar usa solo el USO RECOMENDADO de la tabla («de 3 a 8 gramos» no nombra etapa). Megasupply asigna las páginas del PDF por su texto, no por número. AlgaMar lee la página con `r.jina.ai` y la ficha desde `<id>.filesusr.com` (403 en el dominio propio) y falla si la página deja de enlazar esa ficha.
- **Enlaces permanentes de WordPress rotos (R17.1, ARY):** si `/<slug>/` da 404 pero la portada es WordPress, se pide `/?pagename=<slug>` (consulta nativa, no pasa por el `.htaccess`). Una ficha enlazada desde una pestaña se usa solo si su nombre coincide con la pestaña.
- **Fichas en PNG transparente (R17.2, ARECA):** antes de Tesseract se compone la imagen sobre fondo blanco (`--psm 6`); si no, el OCR solo ve el encabezado. Las fichas se emparejan por orden con los títulos y se exige igual cantidad.
- **PDF con marca de agua rotada (R17.5, Epicore):** se extrae con `pymupdf` y se descartan las líneas con `dir` no horizontal. Proteína: mínimo garantizado frente a la tabla de composición, con `resolver_campo` (gana `garantizado`).

### Regla de `etapa_skt`: una columna, criterio propio de Skretting

Se calcula a partir del **tamaño del pellet** y no de cómo llama a la etapa el competidor:

- Etapa más temprana del ciclo `larva` (R4.10: antes, la etapa del competidor), o división Larvicultura de Agripac → `Hatchery`, **aunque tenga tamaño**. Nicovita Origin (0.3-0.8 mm) hoy marca `post_larva` y sale `Nursery`: pendiente de confirmar
- menos de 1.6 mm → `Nursery`
- 1.6 mm → `Pre Grower`
- más de 1.6 mm → `Grower` (sin distinguir entre pellet y extruido; p. ej. 1.7 mm → `Grower`)
- **Rango** (`1.4-2.0`): manda el tamaño mínimo.
- **Sin tamaño:** se usa la etapa del competidor como respaldo: `post_larva` y `precria` → `Nursery`, `post_transferencia` → `Pre Grower`, `engorde` → `Grower`. `reproductores` o sin etapa → vacío.
