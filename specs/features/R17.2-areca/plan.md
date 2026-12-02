# R17.2 — Plan

## Archivos que se tocan
- `src/paises/honduras/areca_scraper.py`, `areca_parser.py`, `areca.py` — módulo nuevo
- `src/paises/honduras/__init__.py`, `src/fuentes.py` — registro de `areca`
- `tests/test_areca.py` — un test por REQ
- `tests/fixtures/areca_hn/` — portada, catálogo, dos páginas y 14 imágenes de tabla, descargadas el 2026-12-02
- `src/paises/honduras/README.md` — fuente nueva

## Pasos
1. Fixture y tests (fallan).
2. Implementar.
3. `pytest -q -x tests/test_areca.py`; `pipeline.py --pais honduras --empresa areca`.
4. Validar ≥3 productos y completar `validation.md`.
5. `[x]` en el roadmap → commit `R17.2: ...`.

## ¿Cambia la constitución?
`tech-stack.md`: OCR de PNG con transparencia (componer sobre blanco antes de Tesseract). `decisiones.md`: regla de evidencia del 2026-12-02 (distribuidora local + ficha).
