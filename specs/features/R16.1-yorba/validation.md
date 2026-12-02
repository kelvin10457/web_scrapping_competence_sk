# R16.1 — Validación

## Requisito → test
| REQ | Test | Estado |
|---|---|---|
| REQ-1 | `tests/test_yorba.py::test_req1_solo_migaja_y_micropellet` | ✅ |
| REQ-2 | `tests/test_yorba.py::test_req2_una_fila_por_proteina_sin_repetidos` | ✅ |
| REQ-3 | `tests/test_yorba.py::test_req3_campos_y_vacios` | ✅ |
| REQ-4 | `tests/test_yorba.py::test_req4_registrado_y_run` | ✅ |

## Validación contra la fuente real (≥3 productos)
Página viva descargada el 2026-12-02 por `pipeline.py --pais mexico --empresa yorba` (mismo contenido que el fixture).

| Producto | Campo | Fuente dice | CSV dice |
|---|---|---|---|
| Migaja Estándar | proteína | «40% / 40% / 35% / 30% proteínas» | 3 filas: 40, 35, 30 (el 40 repetido, una sola) |
| Migaja Plus | proteína | «40% / 35% / 30% / 25% proteínas» | 4 filas: 40, 35, 30, 25 |
| Micropellet Estándar | proteína | «40% / 35% / 30% proteínas» | 3 filas: 40, 35, 30 |
| Micropellet Plus | proteína | «40% / 35% / 30% / 25% proteínas» | 4 filas: 40, 35, 30, 25 |
| Todos | tamaño, saco, etapa | no publicados | vacíos |
| Pulido / Cascarilla de arroz, Diatosil | — | subproductos / producto para estanque | sin filas |

## Conteo antes → después
Yorba: 0 → 14 filas. `tipo_presentacion` «Migaja» (7) y «Micropellet» (7) quedan fuera de la lista oficial y aparecen en `data/presentaciones_nuevas.csv` para que el usuario decida si entran o se mapean. 0 conflictos.

## Resultado
`pytest -q -x tests/test_yorba.py`: 4 pasan · suite completa al cierre de R16 · commit: ver `git log` (`R16.1: ...`).
