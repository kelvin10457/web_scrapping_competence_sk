# R17.5 — Plan

## Archivos que se tocan
- `src/paises/ecuador/epicore_scraper.py`, `epicore_parser.py`, `epicore.py` — módulo nuevo
- `src/paises/ecuador/__init__.py`, `src/fuentes.py` — registro de `epicore`
- `tests/test_epicore_ec.py` — un test por REQ
- `tests/fixtures/epicore_ec/` — portada y 5 fichas PDF (2026-12-02)
- `src/paises/ecuador/README.md` — fuente nueva

## Pasos
1. Fixture y tests (fallan).
2. Implementar.
3. `pytest -q -x tests/test_epicore_ec.py`; `pipeline.py --pais ecuador --empresa epicore`.
4. Validar ≥3 productos; `validation.md` con la búsqueda de LiquaLife, INVE y ARPods.
5. `[x]` en el roadmap → commit. Al final, `pytest -q` y el pipeline completos.

## ¿Cambia la constitución?
`tech-stack.md`: PDF con marca de agua rotada → solo texto horizontal (`pymupdf`, `line["dir"]`).
