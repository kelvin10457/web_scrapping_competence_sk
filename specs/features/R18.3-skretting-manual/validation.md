# R18.3 — Validación

## Requisito → test
| REQ | Test | Estado |
|---|---|---|
| REQ-1 | `tests/test_skretting_manual.py::test_req1_lee_las_diez_filas_con_origen`, `::test_req1_rechaza_otra_empresa` | ✅ |
| REQ-2 | `tests/test_skretting_manual.py::test_req2_normaliza_y_recalcula` | ✅ |
| REQ-3 | `tests/test_skretting_manual.py::test_req3_la_fila_del_usuario_gana_al_pasante` | ✅ |
| REQ-4 | `tests/test_skretting_manual.py::test_req4_presentaciones_nuevas_en_la_lista`, `tests/test_excel_validado.py::test_req5_...` (0 fuera de lista), `tests/test_schema.py` | ✅ |
| REQ-5 | `tests/test_skretting_manual.py::test_req5_cierre_con_epicore_y_skretting_manual`, `tests/test_cierre_ecuador.py` | ✅ |

Fixture: `tests/fixtures/ecuador_comercial/Skretting_manual.xlsx`, copia de las 10 filas tal como las pasó el usuario.

## Contra lo que cargó el usuario
| Fila | Usuario escribió | Publicado | En `_conflictos.csv` |
|---|---|---|---|
| 2 (Optiline Extruido) | 0,8 · Nursery | 0.8 · Nursery | — |
| 6 (Optiline Extruido 1,6 · 35) | Grower | Pre Grower | `etapa_skt` |
| 9 (Optiline Pellet 1,8 · 35) | engorde | engorde (el pasante decía precría) | `etapa_precria`, `etapa_engorde` |
| 10–11 (Ignis, Invita) | larva · Nursery | larva · Hatchery | `etapa_skt` |

(Fila de Excel = fila del usuario + 1.)

## Conteo antes → después
- `Skretting.xlsx`: 29 → 38 filas (9 nuevas y 1 combinada con el pasante). Los demás libros del cierre no cambian de contenido. Total: 323 → 332.
- `_conflictos.csv`: 80 → 85.
- Lista oficial de presentaciones: 13 → 17 valores; 0 filas publicadas quedan fuera.

## Resultado
`pytest -q`: 467 pasan (465 en la corrida completa + 2 de `test_pipeline.py` que usaban «Hojuela» como valor fuera de la lista) · commit `R18.3`.
