# R18.1 — Validación

## Requisito → test
| REQ | Test | Estado |
|---|---|---|
| REQ-1 | `tests/test_skretting_ecuador.py::test_req1_una_fila_por_sku` | ✅ |
| REQ-2 | `tests/test_skretting_ecuador.py::test_req2_atributos_propios_de_skretting` | ✅ |
| REQ-3 | `tests/test_skretting_ecuador.py::test_req3_etapas_y_salud` | ✅ |
| REQ-4 | `tests/test_skretting_ecuador.py::test_req4_origen_por_fila`, `tests/test_cierre_ecuador.py` | ✅ |
| REQ-5 | `tests/test_skretting_ecuador.py::test_req5_pasante_nuevo_y_reporte_renombrado`, `tests/test_cierre_ecuador.py` | ✅ |

Fixture: `tests/fixtures/ecuador_comercial/cuadro_skretting.xlsx`, copia celda por celda de la hoja real.

## Validación contra la fuente real (≥3 productos)
| Fila de la fuente | Fuente dice (Etapa · línea · tipo · partícula · proteína) | `Skretting.xlsx` dice |
|---|---|---|
| 2 | INICIO · Masterline · Extruido · 0,8 · 35 | Masterline · Extruido · 0.8 · 35 · precría + post-transferencia (también fila de TRANSICIÓN) · Nursery |
| 4 | INICIO · Wellness · Micro Extruido · 0,8 · 42 | Wellness · Microextruido · 0.8 · 42 · precría · Nursery |
| 5 | INICIO · Elevia · Micro Extruido · 350 · 60 | Elevia · Microextruido · 0.35 (micras) · 60 · precría · Nursery |
| 59, 116, 121 | TRANSICIÓN/SALUD · Lorica · Extruido · 1,2 · 42 | Lorica · Extruido · 1.2 · 42 · post-transferencia · salud = True |

## Conteo antes → después
- Cuadro: 131 filas; 11 «Ninguno»; 120 apariciones → 29 SKUs Skretting.
- Cierre de Ecuador: 282 filas en 10 libros → 323 en 12 (+29 Skretting, +12 Epicore, que estaba en `FUENTES` desde R17.5 sin republicar). Las 10 marcas previas tienen las mismas filas; HAID cambia solo el orden (`haid.csv` se regeneró en 93d84e4).
- `_conflictos.csv`: 80 → 80. Las trazas del pasante pasan de `reporte_viejo` a `REPORTE DE COMPETENCIA`.

## Resultado
`pytest -q`: 450 pasan (449 en la corrida completa + `test_powerbi_contrato` corregido de 282 a 323 filas) · commit `R18.1`.
