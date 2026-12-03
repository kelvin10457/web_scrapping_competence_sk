# R18.2 — Validación

## Requisito → test
| REQ | Test | Estado |
|---|---|---|
| REQ-1 | `tests/test_excel_validado.py::test_req1_formato_sin_cambiar_datos`, `tests/test_powerbi_contrato.py` | ✅ |
| REQ-2 | `tests/test_excel_validado.py::test_req2_validaciones_en_modo_detener` | ✅ |
| REQ-3 | `tests/test_excel_validado.py::test_req3_regla_etapa_skt` (6 casos), `::test_req3_formula_etapa_skt` | ✅ |
| REQ-4 | `tests/test_excel_validado.py::test_req4_mensajes_de_ayuda` | ✅ |
| REQ-5 | `tests/test_excel_validado.py::test_req5_publicados_formateados_y_coherentes` | ✅ |

## Contra los datos reales
| Caso | Esperado | Resultado |
|---|---|---|
| Fila 4 del usuario: Optiline 1,6 · Pre Grower | aceptada | ✅ |
| Fila 5: Optiline 1,6 · Grower | rechazada (1.6 es Pre Grower) | ✅ |
| Filas 9–10: Ignis/InVita · larva · Nursery | rechazadas (con larva es Hatchery) | ✅ |
| 646 filas publicadas (39 libros) | `etapa_skt` coherente, sin coma, rangos válidos | ✅ |

## Conteo antes → después
- Republicados 50 libros (12 del cierre de Ecuador y 38 de `data/powerbi/`): 0 cambian de datos (comparación celda por celda contra la copia previa); `origenes.csv` y `_conflictos.csv` sin cambios.
- 20 filas con `tipo_presentacion` fuera de la lista oficial quedan como pendiente (`specs/revision_pendiente.md`).

## Resultado
`pytest -q`: 461 pasan · commit `R18.2`.
