# R13.1 — Validación de Bernaqua México (2026-11-20)

## Requisito → test

Los cinco tests de `tests/test_bernaqua.py` usan la categoría y fichas reales del sitio mexicano, la etiqueta original y el texto OCR obtenido de los PDF enlazados (sin red al correr pytest).

| REQ | Test |
|---|---|
| 1 | `test_req1_descubre_las_nueve_fichas_mexicanas` |
| 2 | `test_req2_exige_evidencia_del_producto_y_no_de_la_plantilla` |
| 3 | `test_req3_extrae_campos_de_cada_ficha_sin_heredar` |
| 4 | `test_req4_registro_mexico_y_recorrido_completo_sin_red` |
| 5 | `test_req5_pdf_calibres_empaques_y_etapas_por_variante` |

## Contraste de fichas con la corrida real

`pipeline.py --pais mexico --empresa bernaqua` en una copia temporal con los insumos locales: descarga de la [categoría mexicana](https://www.acuacultura.com.mx/productos-marcas/bernaqua/), nueve fichas y sus anexos pertinentes; 11 filas. Se compararon los datos extraídos con el HTML de cada ficha y las secciones de tamaños y envasado de los dos PDF originales.

| Fuente | Qué publica para camarón | Resultado en `data/processed/mexico/bernaqua.csv` |
|---|---|---|
| [MeM Camarón](https://www.acuacultura.com.mx/productos/mem-camaron/) | Larvas, microextrusión, 56% | Larva, Microextruido, 56; calibre vacío |
| [Royal Caviar](https://www.acuacultura.com.mx/productos/royal-caviar/) | Dieta microcapsulada para larvas, 55%; varios tamaños sin medida | Larva, Microencapsulado, 55; calibre vacío |
| [Royal Seafood](https://www.acuacultura.com.mx/productos/royal-seafood/) | Micropartículas, postlarvas, 54%; sin medida ni kilos | Post larva, Microparticulado, 54; tamaño y empaque vacíos también en el master |
| [Royal Oyster](https://www.acuacultura.com.mx/productos/royal-oyster/) · [PDF](https://www.acuacultura.com.mx/wp-content/uploads/2023/08/ficha_tec_royal_oyster.pdf) | Dieta de maduración por extrusión en frío, 50%, 3 mm, botes de 5 kg | Reproductores, Extruido, 50, 3 mm, 5 kg |
| [BioSpheres](https://www.acuacultura.com.mx/productos/biospheres-alimento-zoea-mysis-pl-50-pl-300/) · [PDF](https://www.acuacultura.com.mx/wp-content/uploads/2023/08/ficha_tec_biospheres.pdf) | Zoea 20–60 µm, Mysis 50–100 µm, PL 150 100–200 µm, PL 300 200–400 µm; proteína 55% | Cuatro filas: 0.02–0.06, 0.05–0.1, 0.1–0.2, 0.2–0.4 mm. Primer par: larva y 0.5/4 kg; segundo par: post larva y 1/5 kg |
| [MeM Nature](https://www.acuacultura.com.mx/productos/mem-nature/) · [etiqueta](https://www.acuacultura.com.mx/wp-content/uploads/2023/08/mem-nature-2.png) | «Supplementary feed for shrimp larvae and post-larvae» en el envase, 59% en el análisis | Larva y post larva, Microextruido, 59 |

**Exclusión:** [Artemia Cysts](https://www.acuacultura.com.mx/productos/artemia-cysts/) muestra otro envase pero copia la descripción, la recomendación y el PDF de BioSpheres. No genera filas.

**Conflicto:** PL 50 en el título del sitio y en el encabezado del análisis; PL 150 en «Tamaños disponibles», dosificación y envasado del PDF. Prevalece el nombre junto al calibre. Registrado en `data/processed/mexico/_conflictos.csv`.

## Conteo antes → después

Bernaqua México: 0 → 8 referencias en 11 filas; 11/11 con proteína y URL, cinco con tamaño y empaque. México: 151 → 162 filas en su master; master general: 407 → 418. Se comprobó por comparación de filas que los datos anteriores no cambiaron en ninguno de los dos masters (CSV y Excel). El Excel de Power BI contiene 11 filas y ocho URL de producto distintas. Se publicaron sólo los archivos nuevos y los agregados afectados; no se regeneraron salidas de Ecuador en el repositorio.

## Resultado

Tests específicos: 5 pasaron. Suite completa: `.venv/bin/python -m pytest -q` → **385 pasaron** (36.09 s).
