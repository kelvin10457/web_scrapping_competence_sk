# R17.5 — Validación

## Búsqueda por competidor (2026-12-02)
| Competidor | Ecuador | Centroamérica | Resultado |
|---|---|---|---|
| **Epicore** | [Portada](https://www.epicorebionetworks.com/): «Latin American Operations, Epicore Ecuador S.A., Km. 11 Vía La Costa – Solar No. 5, Guayaquil, +593.4.2990663». Fichas PDF en español con «Registro Sanitario No: SCI-R…» | «Latin American Operations» no nombra a ningún país centroamericano | **12 filas en Ecuador** |
| Cargill LiquaLife | Búsqueda web: solo la página global de Cargill y el ensayo BIOGEMAR 2021, sin ficha | R17.4: Cargill no publica dietas | sin filas |
| INVE | `inveaquaculture.com/product/*`: solo «Contact us», sin datos ni PDF (R17.3) | Honduras: Servigroup acreditado (R13.2, RTN), pero sus páginas solo dan tamaños, sin análisis. Panamá: R17.3 `[-]` | sin filas |
| Reed ARPods | `megasupplyecuador.com`: 403, desafío Cloudflare. Agrizon (canal de Megasupply) no lista ARPods | Megasupply Centroamérica: 403 (R11.1) | sin filas |

## Requisito → test
| REQ | Test | Estado |
|---|---|---|
| REQ-1 | `tests/test_epicore_ec.py::test_req1_oficina_ecuador_y_fichas_de_alimento` | ✅ |
| REQ-2 | `tests/test_epicore_ec.py::test_req2_una_fila_por_variante_y_tamano` | ✅ |
| REQ-3 | `tests/test_epicore_ec.py::test_req3_proteina_garantizada_y_conflictos` | ✅ |
| REQ-4 | `tests/test_epicore_ec.py::test_req4_presentacion_etapas_empaque_y_registro` | ✅ |

## Validación contra la fuente real (≥3 productos)
| Producto | Campo | Ficha dice | Excel dice |
|---|---|---|---|
| Epifeed AR1 | proteína / tamaño / empaque | «Proteína mín. 10%»; composición 14; «de 50 a 125 µm»; «botellas de plástico de 1kg» | 10 (conflicto registrado) / 0.05-0.125 / 1 (CSV) |
| Epifeed LHF2 | proteína / tamaño | «Proteína mín. 11%»; tabla LHF2 15; «LHF2 = 85 µm» | 11 (conflicto) / 0.085 |
| Epibal O 700 | proteína / presentación / etapa | «proteínas (mín.) 56.0%»; «ALIMENTO MICROEXTRUIDO EN FRÍO PARA ETAPAS POSTLARVALES» | 56 / Microextruido / post_larva |
| Epicap O 200-300 µm | proteína / empaque | «proteínas (mín.) 57.0%»; «Frasco PET de 0.4 kg…; Tacho PP de 5.0 kg» | 57 / vacío (dos presentaciones) |
| Epi-Algae | proteína | «proteínas (mín.) 3.0%»; composición del producto húmedo 3.7 | 3 (conflicto) |

## Conteo antes → después
Epicore Ecuador: 0 → 12 filas. Conflictos en `data/processed/ecuador/_conflictos.csv`: 4 (Epifeed AR1, LHF1, LHF2 y Epi-Algae; gana el mínimo garantizado).

## Resultado
`pytest -q -x tests/test_epicore_ec.py`: 4 pasan · pipeline `--pais ecuador --empresa epicore`: 12 filas en `data/powerbi/ecuador/Epicore.xlsx`.
