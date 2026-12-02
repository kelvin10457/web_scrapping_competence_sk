# R17.1 — Validación

## Búsqueda de la fuente (2026-12-02)
| Intento | Resultado |
|---|---|
| Wayback CDX `aryagroindustrial.com*` con comodín | solo portada, feeds, robots y recursos de tema/plugins; ninguna página de cultivo |
| Wayback CDX `*.aryagroindustrial.com*`, `.mx`, `.com.mx` | sin capturas |
| archive.today (`archive.ph/newest/…`) | sin respuesta |
| `r.jina.ai` | «Target URL returned error 404» |
| `wp-json/wp/v2/…`, `sitemap.xml`, `wp-sitemap.xml` | 404 (mismo `.htaccess` roto) |
| Búsqueda web | el índice todavía tiene `/cultivo-semi-intensivo/` con las seis dietas |
| **`https://aryagroindustrial.com/?pagename=cultivo-semi-intensivo`** (y `…=cultivo-intensivo`) | **200, página completa con pestañas y fichas PDF** |

## Requisito → test
| REQ | Test | Estado |
|---|---|---|
| REQ-1 | `tests/test_ary.py::test_req1_urls_fichas_y_error_sin_pestanas` | ✅ |
| REQ-2 | `tests/test_ary.py::test_req2_una_fila_por_pestana` | ✅ |
| REQ-3 | `tests/test_ary.py::test_req3_ficha_solo_si_coincide`, `::test_req3_proteina_distinta_va_a_conflictos` | ✅ |
| REQ-4 | `tests/test_ary.py::test_req4_campos_fijos_y_registro` | ✅ |

## Validación contra la fuente real (≥3 productos)
| Producto | Campo | Fuente dice | Excel dice |
|---|---|---|---|
| Camarón 35/7 Cultivo semi intensivo | proteína | pestaña «Mínimo 35%»; ficha «PROTEINA CRUDA, MÍNIMO 35.0%» | 35 |
| Camarón 35/7 Cultivo semi intensivo | tamaño / presentación | ficha «ARY TOTAL NUTRITION 35/7 PELLET 2.4 MM» | 2.4 / Pellet |
| Camarón 35/8 Cultivo semi intensivo | tamaño / presentación | ficha «… 35/8 MICROPELLET 2.0 MM» | 2 / Micropellet |
| Camarón 40/9 Cultivo semi intensivo | tamaño / presentación | ficha «… 40/9 STARTER 1.8 MM» (Starter no es presentación) | 1.8 / vacío |
| Camarón 28/7 Cultivo intensivo | proteína / ficha | pestaña «Mínimo 28%»; enlaza la ficha del 40/9 | 28 / tamaño vacío |
| todas | empaque | «Sacos de polipropileno de 25 kg» | 25 (CSV) |

## Conteo antes → después
ARY: 0 → 11 filas (6 semi intensivo + 5 intensivo). Conflictos registrados: 0 (la proteína de las 3 fichas válidas coincide con la pestaña).

## Resultado
`pytest -q -x tests/test_ary.py`: 5 pasan · pipeline `--pais mexico --empresa ary`: 11 filas en `data/powerbi/mexico/ARY Agroindustrial.xlsx`.
