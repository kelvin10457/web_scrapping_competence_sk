# R12.2 — Validación (2026-11-20)

## Requisito → prueba

| Requisito | Prueba en `tests/test_farallon.py` |
|---|---|
| REQ-1: identidad comercial y titular oficial | `test_req1_identidad_contra_pga` |
| REQ-2: sólo reproductores, extrusión y campos sin publicar | `test_req2_tecnologia_etapa_y_campos_no_publicados` |
| REQ-3: tres pesos en una fila | `test_req3_empaques_no_multiplican_sku` |
| REQ-4: ejecución desde el registro, país y empaquetado | `test_req4_fuente_activa_y_empaquetada` y lectura del Excel generado |

Primero falló la colección por ausencia del parser. Tras implementarlo, los tests de Farallon, NasaFeed e Italcol dieron **15 passed**.

## Contraste de las cinco filas de Panamá

| Producto | Evidencia | Resultado en `master_panama.csv` |
|---|---|---|
| MateMAX | [Sea Technology](https://seatechpanama.com/matemax/): «Dieta semi húmeda extruida», reproductores durante la maduración. La proteína se menciona sin porcentaje. Cajas de 1 y 2 kg y baldes de 10 kg. [MIDA/PGA](https://mida.gob.pa/wp-content/uploads/2026/01/Alimentos-registrados-en-PGA.pdf): MATEMAX, Farallon Aquaculture, RA-2550-25, hasta 2030-12-09. | 1 fila de Farallon Aquaculture, `Extruido`, sólo `etapa_reproductores`; `empaque_kg=1,2,10`. Proteína, calibre, extremos y `etapa_skt` vacíos. |
| AQUANASA 25 | [Ficha Línea Premium](https://web.archive.org/web/20240830070946id_/https://nasafeed.com/files/Ficha-Tecnica-Linea-Premium-Aquanasa.pdf): 25 % mínimo, pellet de postlarva a cosecha. La ficha no asigna calibre por proteína. | 25 %, Pellet, Nursery, sin calibre. |
| AQUANASA 30 | Misma tabla, segunda columna de proteína mínima. | 30 %, Pellet, Nursery, sin calibre. |
| AQUANASA 35 | Misma tabla, tercera columna de proteína mínima. | 35 %, Pellet, Nursery, sin calibre. |
| AQUACAMARON 35 | [Italcol](https://italcol.com/producto/camaron-levante/): proteína mínima 35 %, hasta peso de cosecha; el peso vivo no es calibre. | 35 %, engorde, Grower, sin calibre. |

HTML comercial guardado en `tests/fixtures/seatech_matemax.html`. La descarga del PDF PGA coincidió con el fixture de R8.9 (SHA-256 `defa3066acc29cec6ee050db18fe6a1e4927d09317a9ba1481c029d18d4c1d38`). Para la regresión se usaron las fichas reales guardadas de NasaFeed e Italcol.

## Publicación

`src/pipeline.py --pais panama --empresa farallon`, en una copia aislada del árbol de datos: **1 producto, 0 conflictos nuevos**. Panamá pasó de 4 a 5 filas; sin proteína, de 0 a 1; sin calibre, de 4 a 5. Se comprobó la hoja `datos` de `Farallon Aquaculture.xlsx`: 1 fila y las 16 columnas vigentes. El master regional y el global sólo agregan MateMAX. Los seis libros de `data/cierres/ecuador/` no presentan diferencias con `a5573a7`.

Suite completa: `.venv/bin/python -m pytest -q` → **378 passed**, incluida la verificación SHA-256 del cierre de Ecuador.
