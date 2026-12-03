# R18.1 — SKUs de Skretting del cuadro del pasante

> Roadmap: [R18.1](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
El cierre de Ecuador (`data/cierres/ecuador/`) no tiene Skretting: la misión la dejaba afuera por ser la empresa del usuario. El usuario pide agregarla con lo que trae el Excel del pasante, ahora `(BI)2026 data comparativa por SKU y competidores.xlsx`. La hoja «Cuadro competidores Tabla» (131 filas) empareja cada producto competidor con su equivalente Skretting y tiene columnas propias para Skretting: «Equivalencia Skretting», «Tipo de partícula», «Partícula Skretting» y «Proteína Skretting (%)». Además, la hoja `reporte_viejo` pasó a llamarse `REPORTE DE COMPETENCIA` (mismas 10 columnas, idénticas, más 18 de certificaciones), y hoy rompe `leer_pasante`.

## Requisitos
- **REQ-1:** `ecuador_comercial.leer_skretting(xlsx)` devuelve una fila por SKU Skretting distinto (línea + tipo + partícula + proteína): 29 en la hoja actual, con `pais = ecuador`, `empresa = Skretting` y `nombre_producto` = línea. «Ninguno» no es un SKU.
- **REQ-2:** atributos de las columnas Skretting, normalizados con `schema`: «0,8» → `0.8`; Pelletizado/Extruido/Micro Extruido con la misma tabla de procesos del pasante; proteína numérica. La partícula de Elevia sin unidad es micras (350 → `0.35`, 10-100 → `0.01-0.1`).
- **REQ-3:** las etapas de un SKU son la unión de su columna «Etapa» (INICIO → precría, TRANSICIÓN → post-transferencia, ENGORDE → engorde). SALUD pone `es_producto_de_salud = True`. `etapa_skt` sale de `schema.etapa_skt_from_row`.
- **REQ-4:** cada SKU lleva como origen `pasante:Cuadro competidores Tabla!<fila>` por cada fila que lo nombra. `publicar` escribe `Skretting.xlsx` (16 columnas) en el cierre, con su traza en `origenes.csv`.
- **REQ-5:** `PASANTE` apunta al archivo nuevo y `leer_pasante` lee `REPORTE DE COMPETENCIA` (o `reporte_viejo` si es un archivo viejo). Los otros libros del cierre no cambian de contenido.

## Fuera de alcance
- Publicar la tabla de equivalencias competidor ↔ Skretting (el usuario no la quiere).
- Las hojas «CUADRO DE COMPETENCIAS », «Tablas cuadro de competencias», NICOVITA, HAID, CARGILL y BIOMAR, y las 18 columnas de certificación.
- Claims, descripción y beneficios (atributos de marketing).

## Restricciones de la constitución que más pesan acá
- Los atributos del competidor (columnas D–F) nunca se asignan a Skretting.
- Normalizar en el parser con `schema.py` (`normalize_proteina`, `normalize_presentacion`, `detectar_etapas`, `etapa_skt_from_row`).
