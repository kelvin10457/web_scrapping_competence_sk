# R16.3 — Plan

## Archivos que se tocan
- `src/paises/mexico/megasupply.py`, `megasupply_scraper.py`, `megasupply_parser.py` — módulo nuevo
- `src/paises/mexico/__init__.py`, `src/fuentes.py`, `ScraperCompetencia.spec` — registro
- `src/paises/mexico/README.md` — sección Megasupply
- `tests/test_megasupply.py` — un test por REQ
- `tests/fixtures/megasupply_mx/catalogo_2024_p18-24.pdf` — pp. 18–24 del PDF real (descargado el 2026-12-02)

## Pasos
1. Guardar el fixture y escribir los tests (tienen que fallar).
2. Implementar.
3. `pytest -q -x tests/test_megasupply.py`, después `pipeline.py --pais mexico --empresa megasupply`.
4. Validar contra la fuente real y completar `validation.md`.
5. `pytest -q` completo → `[x]` en el roadmap → commit `R16.3: ...`.

## ¿Cambia la constitución?
No.
