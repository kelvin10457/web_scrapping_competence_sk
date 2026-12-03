# R18.3 — Filas propias de Skretting, lista de presentaciones y Epicore

> Roadmap: [R18.3](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
El usuario cargó a mano 10 filas de Skretting (Optiline ×8, Ignis, InVita). Si se escriben en `Skretting.xlsx`, se pierden al republicar. Traen tamaño con coma y `etapa_skt` incoherente en 3 filas (5, 9 y 10), y una choca con el pasante (Optiline Pellet 1.8 · 35 %: el pasante dice precría y el usuario engorde). Además, el usuario decide sumar 4 presentaciones a la lista oficial y dejar Epicore en el cierre.

## Requisitos
- **REQ-1:** `ecuador_comercial.leer_skretting_manual(xlsx)` lee la hoja `datos` de `data/fuentes/ecuador/Skretting_manual.xlsx` (16 columnas del contrato), una fila por fila con nombre. El origen es `manual:Skretting_manual.xlsx!<fila>`. Una fila que no sea `ecuador`/`Skretting` es un error.
- **REQ-2:** normaliza en el parser: «0,8» → `0.8`. `particula_min/max_mm` y `etapa_skt` se recalculan con `schema` (`parse_particula_range`, `etapa_skt_from_row`). Si el `etapa_skt` escrito difiere del recalculado, queda en `_conflictos.csv`: fila 5 → Pre Grower; filas 9 y 10 → Hatchery.
- **REQ-3:** al publicar, la fila del usuario gana frente al pasante en el mismo SKU (Optiline Pellet 1.8 · 35 → engorde) y el choque queda en `_conflictos.csv`. `Skretting.xlsx` pasa de 29 a 38 filas (9 nuevas y 1 combinada).
- **REQ-4:** `TIPO_PRESENTACION_OFICIAL` incluye Micropellet, Migaja, Microesferizado y Hojuela; todas las filas publicadas cumplen la lista.
- **REQ-5:** Epicore sigue en el cierre (12 filas). Total: 332 filas en 12 libros.

## Fuera de alcance
- Cargas manuales de competidores en Ecuador (siguen fuera, decisión 2026-12-01).

## Restricciones de la constitución que más pesan acá
- Normalizar en el parser con `schema`; los choques se resuelven con `schema.resolver_campo` y quedan en `_conflictos.csv`.
