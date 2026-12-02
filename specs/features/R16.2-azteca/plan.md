# R16.2 — Plan

## Archivos que se tocan
- `src/paises/mexico/azteca.py`, `azteca_scraper.py`, `azteca_parser.py` — módulo nuevo
- `src/paises/mexico/__init__.py`, `src/fuentes.py`, `ScraperCompetencia.spec` — registro
- `src/paises/mexico/README.md` — sección Azteca
- `tests/test_azteca.py` — un test por REQ
- `tests/fixtures/azteca_mx/planta-de-produccion.html` — página real descargada el 2026-12-02

## Pasos
1. Guardar el fixture y escribir los tests (tienen que fallar).
2. Implementar.
3. `pytest -q -x tests/test_azteca.py`, después `pipeline.py --pais mexico --empresa azteca`.
4. Validar contra la fuente real y completar `validation.md`.
5. `pytest -q` completo → `[x]` en el roadmap → commit `R16.2: ...`.

## ¿Cambia la constitución?
No.
