# R16.1 — Plan

## Archivos que se tocan
- `src/paises/mexico/yorba.py`, `yorba_scraper.py`, `yorba_parser.py` — módulo nuevo
- `src/paises/mexico/__init__.py`, `src/fuentes.py`, `ScraperCompetencia.spec` — registro
- `src/paises/mexico/README.md` — sección Yorba
- `tests/test_yorba.py` — un test por REQ
- `tests/fixtures/yorba_mx/servicios-y-productos.html` — página real descargada el 2026-12-02

## Pasos
1. Guardar el fixture y escribir los tests (tienen que fallar).
2. Implementar.
3. `pytest -q -x tests/test_yorba.py`, después `pipeline.py --pais mexico --empresa yorba`.
4. Validar contra la fuente real y completar `validation.md`.
5. `pytest -q` completo → `[x]` en el roadmap → commit `R16.1: ...`.

## ¿Cambia la constitución?
No.
