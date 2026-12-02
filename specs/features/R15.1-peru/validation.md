# R15.1 — Validación

## Requisito → test
| REQ | Test | Estado |
|---|---|---|
| REQ-1 | `tests/test_r15_1_peru.py::test_req1_peru_es_pais_con_fuente_nicovita_y_fuente_url` (+ `test_schema`, `test_fuentes`, `test_powerbi_contrato` con `peru`) | ✅ |
| REQ-2 | `test_req2_listado_real_y_alias_sin_pais_repetido` | ✅ |
| REQ-3 | `test_req3_captcha_se_lee_por_r_jina_y_se_cachea`, `test_req3_lector_sin_la_pagina_mantiene_el_bloqueo`, `test_req3_ficha_pdf_bloqueada_se_baja_de_wayback` | ✅ |
| REQ-4 | `test_req4_siete_dietas_peruanas_con_sus_skus` (listado + 11 páginas reales, fichas reales) | ✅ |
| REQ-5 | Corrida real `pipeline.py --pais peru --empresa nicovita` (abajo) | ✅ |

## Corrida real (2026-12-01)
- 1.ª corrida: las 11 páginas se leyeron por `r.jina.ai` (nicovita.com devolvió el captcha de Radware), pero la ficha nueva `FT-NICOVITA-ORIGIN-CAMARON-PC-1.pdf` quedó bloqueada porque `netutil` ya no consulta el dominio después de dos captchas → se agregó el respaldo Wayback (REQ-3, spec corregida antes del código).
- 2.ª corrida: `OK: 31 productos -> data/processed/peru/nicovita.csv` en 26 s. La ficha PC-1 de Wayback (captura 2026-01-21) es idéntica byte a byte a la descargada directo del sitio con User-Agent de navegador.
- `data/powerbi/peru/Nicovita.xlsx`: 17 columnas (contrato + `fuente_url`), 31 filas, 0 `fuente_url` vacías; todas son páginas `nicovita.com/productos/*-peru/` del catálogo `?pais=peru`.

## Validación contra la fuente real (≥3 productos)
Página peruana (título y descripción) + ficha PDF enlazada desde esa página, sección "4. Presentación Comercial".

| Producto | Campo | Fuente dice | Excel dice |
|---|---|---|---|
| Nicovita Origin (`nicovita-origin-peru/`) | nombre | página "Nicovita Origin Perú"; ficha "NICOVITA ORIGIN CAMARÓN" | Nicovita Origin |
| | proteína | "Proteínas (%) Mínimo 45%"; tabla 45% | 45 (3 filas) |
| | tamaño | diámetro 0.3 / 0.5 / 0.8 mm | 0.3, 0.5, 0.8 |
| | presentación | página: "Alimento microesferizado… desde PL 4 a 1 gramo" | Extruido (de la ficha) |
| Nicovita Origin Precria (`nicovita-origin-precria-peru/`) | nombre | página "Origin Precría Perú"; ficha "NICOVITA ORIGIN CAMARÓN PRECRÍA" | Nicovita Origin Precria |
| | proteína | "Proteína (%) Mínimo 40%" | 40 |
| | tamaño | 40% 0.8 mm | 0.8 |
| Nicovita Katal AD (`nicovita-katal-ad-peru/`) | nombre | página "Nicovita Katal Línea agua dulce"; ficha "NICOVITA KATAL CAMARÓN AD" | Nicovita Katal AD |
| | proteína / tamaño | 25% 2.0 · 30% 2.0 · 35% 1.2, 2.0, 2.5 | (25, 2.0) (30, 2.0) (35, 1.2) (35, 2.0) (35, 2.5) |
| Nicovita Térap (`nicovita-terap-peru/`) | nombre | página "Nicovita Térap Perú", "Dieta para el tratamiento de enfermedades"; ficha "NICOVITA TERAP CAMARÓN" | Nicovita Térap, `es_producto_de_salud` = true |
| | proteína / tamaño | 40% 0.8 · 35% 0.8, 1.2, 2.0, 2.5 | (40, 0.8) (35, 0.8) (35, 1.2) (35, 2.0) (35, 2.5) |

Las fichas no publican campos fuera de proteína, diámetro, descripción y empaque: no se completó nada más.

## Conteo antes → después
- Perú: 0 → 31 filas, 7 dietas (Classic 9, Classic AD 3, Katal 5, Katal AD 5, Origin 3, Origin Precria 1, Térap 5). 4 alias deduplicados (`classic-peru-2`, `katal-ad-peru-2`, `katal-peru-engorde-peru`, `terap-peru-2`).
- `master.csv`: 424 → 455 filas. Resto de los Excel de Power BI: contenido idéntico a HEAD. `registros_oficiales.csv`: el cruce MIDA de MateMAX pasa de `sin_match` a `coincide` al regenerar el master (efecto de R12.2/R13.4, sin cambio de código en esta fase).
- Conflictos: 0.

## Resultado
`pytest -q`: 405 pasan · commit: ver `git log` (`R15.1: …`)
