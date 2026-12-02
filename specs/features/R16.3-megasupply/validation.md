# R16.3 — Validación

## Requisito → test
| REQ | Test | Estado |
|---|---|---|
| REQ-1 | `tests/test_megasupply_mx.py::test_req1_once_filas_por_contenido` | ✅ |
| REQ-2 | `tests/test_megasupply_mx.py::test_req2_proteina` | ✅ |
| REQ-3 | `tests/test_megasupply_mx.py::test_req3_tamano_y_empaque` | ✅ |
| REQ-4 | `tests/test_megasupply_mx.py::test_req4_tipo_etapas_empresa_url` | ✅ |
| REQ-5 | `tests/test_megasupply_mx.py::test_req5_registrado_y_run` | ✅ |

## Validación contra la fuente real (≥3 productos)
PDF vivo (46 MB, 52 páginas) descargado el 2026-12-02 por `pipeline.py --pais mexico --empresa megasupply`; mismas 11 filas que el fixture.

| Producto | Campo | Fuente dice (página del PDF) | CSV dice |
|---|---|---|---|
| MegaSphe | proteína / tipo | «Proteína [min.] 55%», «micro extrusión fría» (p. 18) | 55 / Microextruido |
| MegaSphe 250-350 µm | empaque | «Envases de 3 kg: (150-250 µm, 250-350 µm)» y «Envases y bolsas de 10 kg, 12 kg y 20 kg: (250-350µm, …)» (p. 19) | 3,10,12,20 |
| MegaFlake | proteína / empaque | «45%», «Balde con 5, 7, 9 o 10 kg», «hojuelas molidas» (p. 20) | 45 / 5,7,9,10 / Hojuela |
| MEGATURE-M | proteína / empaque / etapa | «Mínimo 45%», «Balde de 10 kg y caja de 20 kg», «reproductores» (p. 21) | 45 / 10,20 / reproductores |
| MegaLikuid C | proteína / tamaño / empaque | «Valores en % Peso Húmedo … 8.5», «C (120-400μm)», «Botellas plásticas de 1 litro» (p. 24) | 8.5 / 0.12-0.4 / vacío |

## Conteo antes → después
Megasupply México: 0 → 11 filas. «Hojuela» (1) queda en `presentaciones_nuevas.csv`. 0 conflictos.

## Corrección de la spec
`empresa` = «Megasupply» (grafía de Ecuador) en vez de «Mega-Supply»: el mismo fabricante con un solo nombre en Power BI.

## Resultado
`pytest -q -x tests/test_megasupply_mx.py`: 5 pasan · suite completa al cierre de R16 · commit `R16.3: ...`.
