# R13.2 — Validación (INVE en Honduras, via Servigroup)

## Requisito → test
| REQ | Test | Estado |
|---|---|---|
| REQ-1 | `tests/test_inve_servigroup_hn.py::test_req1_canal_hondureno_y_frippak_fresh` | ✅ |
| REQ-1 | `test_req1b_tallas_fippak_pl_raceway_breed` | ✅ |
| REQ-2 | `test_req2_filtra_equipo_y_probioticos` | ✅ |
| REQ-3 | `test_req3_registro_fabricante_distribuidor_evidencia` | ✅ |
| REQ-4 | `test_req4_contraste_3_productos` | ✅ |
| REQ-4 | `test_req4b_readme_registro_pais_honduras` | ✅ |

Los tests parsean las páginas reales de Servigroup (fixtures en `tests/fixtures/inve_servigroup_hn/`) y el PDF académico (pdfplumber). Sin red al correr pytest.

## Validación contra la fuente real
Honduras: Servigroup S. de R.L RTN: 06019013599601; catálogo de 11 productos, página 1 y página 2; fixture real descargado el 2026-11-20 (`category_nutricion_animal.html`, `category_nutricion_animal_p2.html`).

### Líneas de INVE verificadas (vs. catálogo de Servigroup)
| Línea | Dato de Servisphere |
|---|---|
| Frippak Fresh | TAMAÑOS DISPONIBLES: #1 CAR (5-30 µm), #2 CD (30-90 µm), #3 CD (90-150 µm) |
| Frippak PL FEEDS ("PL") | TAMAÑOS DISPONIBLES: PL + 150 ULTRA PL + 300 ULTRA |
| Frippak Raceway | Tamaños disponibles: RW+400 |
| BREED-S FRESH | dieta semi-húdma para reproductores de camarón que proporciona hasta 70% de la ingesta diaria de materia seca del animal. Los regímenes de alimentación basados |

### Excluidas del catálogo regional (no alimentos/suplementos para camarón)
- Equipo: Magneta Sep-Art — SEP-Art HandyMag de INVE Aquaculture ha sido desarrollado especialmente para la cosecha de Artemia eclosionada de cistos SEP-Art. Es muy eficiente, y maneja desde volúmenes pequeños hasta volúmenes relativamente grandes, lo que permite una separación completa y rápida de cápsulas vacías y cistos enteros para producir nauplios sin residuos, independientemente de la calidad de la cosecha.
- Probásticos: Sanolife MIC, Sanolife PRO-2, Sanolife PRO-W (Bacillus: colonización digestiva / óptima calidad del agua).

### Contraste de productos (≥3) — fuentes independientes
La fuente independiente es el sitio **reedmariculture.com** ("INVE Aquaculture Products", Naver AI-search de "INVE Frippak"): https://reedmariculture.com/collections/inve-products.

| Producto | Fuente | Dato de la fuente |
|---|---|---|
| Frippak Fresh | Servisphere vs reedmariculture.com | FRiPPAK FRESH, microencapsulated diets for production of penaeid shrimp |
| Frippak PL FEEDS | Servisphere vs reedmariculture.com vs PDF académico | FRiPPAK PL, high quality microparticulated diet for post larval shrimp; PDF académico: Frippak PL+150 (a commercial shrimp larvae and active movement were selected for spawning in feed of INVE Aquaculture) |
| Frippak Raceway | Servisphere vs reedmariculture.com | FRiPPAAK RACEWAY, diet for high density cultures of juvenile shrimp in raceways |
| BREED-S FRESH | Servisphere vs reedmariculture.com | BREED-S FRESH, semi-moist broodstock diet for shrimp |
| ESL EG ARTEMIA | Servisphere vs reedmariculture.com | GSL EG ARTEMIA, cysts selected for their easiness in hatching and consistent enrichment performance |
| Magneta Sep-Art | Servisphere vs reedmariculture.com | SEP-ART D-FENSE HANDYMAG, HandyMag tool allowing for a fast and complete separation of pure nauplii from empty shells and full cysts |

### Conteo
- Sin filas publicadas (R13.2 es verificación/registro en `src/paises/honduras/README.md` + specs). No hay CSV/Excel de cría: la misión compara líneas de alimento para camarón vendidas por cada empresa; aquí se acredita que INVE está vendida en Honduras via Servigroup.

### Resultado
`pytest -q`: 390 pasan (suite completa) · commit: 859f591e33f772e777dac46fd8828ddf8b98cf8a
