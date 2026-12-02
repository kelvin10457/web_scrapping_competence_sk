# R16.4 — Validación

## Requisito → test
| REQ | Test | Estado |
|---|---|---|
| REQ-1 | `tests/test_algamar.py::test_req1_la_pagina_enlaza_la_ficha_y_falla_si_no` | ✅ |
| REQ-2 | `tests/test_algamar.py::test_req2_dos_filas_solo_si_es_la_ficha_de_algamaron` | ✅ |
| REQ-3 | `tests/test_algamar.py::test_req3_campos_de_la_tabla` | ✅ |
| REQ-4 | `tests/test_algamar.py::test_req4_empresa_url_y_run` | ✅ |

## Bloqueo
`kelproducts-eng.com` (página y `/_files/ugd/*.pdf`) → 403 «Checking your request». Página: `r.jina.ai` con `X-Return-Format: html`. PDF: `26c86c.filesusr.com/ugd/…` (host de archivos de Wix, sin desafío). Wayback no tiene copia de la ficha.

## Validación contra la fuente real (≥3 productos)
Ficha viva descargada y leída con OCR el 2026-12-02 por `pipeline.py --pais mexico --empresa algamar`; la tabla se contrastó además con la imagen de la página renderizada. La ficha tiene solo dos productos, así que se contrastan los dos más los campos comunes.

| Producto | Campo | Fuente dice | CSV dice |
|---|---|---|---|
| Micropellet 30/35 | tamaño / saco / uso | «2.00mm * 6.00mm», «25», «DE 3 A 8 GRAMOS» | 2 / 25 / sin etapa |
| Pellet 30/35 | tamaño / saco / uso | «2.40mm * 6.00mm», «25», «DE 8 GRAMOS A LA COSECHA» | 2.4 / 25 / sin etapa |
| Ambos | tipo | «Alimento en pellet extruído (EP) para Camarón de cultivo» | Extruido |
| Ambos | proteína | «Proteína 25-35» (rango) | vacía |
| Ambos | empaque | «Sacos de polipropileno laminado de 25 kg» | 25 |

Fuera: los otros 9 PDF de la página (NBK/AlgaBind, Nutrikelp, ABKELP para abulón, folletos en inglés), revisados uno por uno.

## Conteo antes → después
AlgaMar: 0 → 2 filas. 0 conflictos.

## Resultado
`pytest -q -x tests/test_algamar.py`: 4 pasan · suite completa al cierre de R16 · commit `R16.4: ...`.
