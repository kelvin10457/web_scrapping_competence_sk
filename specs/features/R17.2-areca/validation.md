# R17.2 — Validación

## Evidencia de oferta local (2026-12-02)
- [Portada de ARECA](https://areca.com.gt/), «Centros de distribución → Honduras»: «Distribuidora ARECA Honduras, S.A de C.V: Parque Industrial Honduras Pacific, Carretera sobre Anillo Periférico, Ciudad Valcanes, Choluteca Honduras. Teléfono: (504) 3162-1682».
- Ficha por producto: una imagen «Análisis proximal garantizado» por dieta en las páginas [Camarón (CHT)](https://www.areca.com.gt/producto-camaron-cht/) y [Camarón SHT](https://www.areca.com.gt/camaronsht/).
- Regla aplicada: distribuidora en el país + ficha por producto (decisión del usuario 2026-12-02, como R15.2).

## Requisito → test
| REQ | Test | Estado |
|---|---|---|
| REQ-1 | `tests/test_areca.py::test_req1_distribuidora_honduras_y_ocr` | ✅ |
| REQ-2 | `tests/test_areca.py::test_req2_doce_filas_en_orden` | ✅ |
| REQ-3 | `tests/test_areca.py::test_req3_proteina_de_la_ficha_y_conflicto` | ✅ |
| REQ-4 | `tests/test_areca.py::test_req4_campos_y_registro` | ✅ |

## Validación contra la fuente real (≥3 productos)
| Producto | Campo | Fuente dice | Excel dice |
|---|---|---|---|
| Camarón 25% | proteína | imagen `71-Group-52.png`: «Proteína cruda mínima 25%» | 25 |
| Camarón SHT 40% | proteína | imagen `83-Group-60.png`: «Proteína cruda mínima 40%» | 40 |
| Camarón SHT 30% | proteína | imagen `Group-62.png`: «Proteína cruda mínima 30» (sin «%») | 30 |
| Camarón 28% | presentación | página CHT: «El alimento peletizado sigue siendo…» | Pellet |
| Camarón SHT 25% | presentación | catálogo: «Líneas disponibles de alimentos peletizado: SHT: …» | Pellet |

## Conteo antes → después
ARECA Honduras: 0 → 12 filas (6 CHT + 6 SHT). Conflictos: 0 (las 12 fichas coinciden con su título). Las fichas de OCR se leen todas: el PNG transparente se compone sobre blanco.

## Resultado
`pytest -q -x tests/test_areca.py`: 4 pasan · pipeline `--pais honduras --empresa areca`: 12 filas en `data/powerbi/honduras/ARECA.xlsx`.
