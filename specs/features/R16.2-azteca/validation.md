# R16.2 — Validación

## Requisito → test
| REQ | Test | Estado |
|---|---|---|
| REQ-1 | `tests/test_azteca.py::test_req1_una_fila_por_tarjeta` | ✅ |
| REQ-2 | `tests/test_azteca.py::test_req2_proteina_y_saco` | ✅ |
| REQ-3 | `tests/test_azteca.py::test_req3_etapas_tipo_y_vacios` | ✅ |
| REQ-4 | `tests/test_azteca.py::test_req4_registrado_y_run` | ✅ |

## Validación contra la fuente real (≥3 productos)
Página viva descargada el 2026-12-02 por `pipeline.py --pais mexico --empresa azteca`.

| Producto | Campo | Fuente dice | CSV dice |
|---|---|---|---|
| Alimento Iniciador | proteína / saco / etapa / tipo | «(40%)», «Saco de 25 Kg», «Etapa Temprana – Larva», «siembra», «Micro-pellets» | 40 / 25 / larva + precría / Micropellet |
| Alimento Crecimiento | proteína / saco / etapa | «(35% proteína)», «Saco de 40 Kg», «Etapa Intermedia – Desarrollo» | 35 / 40 / vacía |
| Alimento Engorde Premium | proteína / saco / etapa | sin %, «Saco de 40 Kg», «Etapa Final – Cosecha» | vacía / 40 / engorde |

Hallazgo: las tarjetas del proceso de la planta (Formulación, Extrusión, Secado) usan la misma clase `.product-card`; el parser lee solo la grilla bajo «Nuestras Versiones de Alimento».

## Conteo antes → después
Nutrimentos Acuícolas Azteca: 0 → 3 filas. 0 conflictos.

## Resultado
`pytest -q -x tests/test_azteca.py`: 4 pasan · suite completa al cierre de R16 · commit `R16.2: ...`.
