# R16.4 — Plan

## Archivos que se tocan
- `src/paises/mexico/algamar.py`, `algamar_scraper.py`, `algamar_parser.py` — módulo nuevo
- `src/paises/mexico/__init__.py`, `src/fuentes.py`, `ScraperCompetencia.spec` — registro
- `src/paises/mexico/README.md` — sección AlgaMar
- `tests/test_algamar.py` — un test por REQ
- `tests/fixtures/algamar_mx/` — página (vía r.jina.ai), ficha PDF real y su texto OCR (2026-12-02)

## Pasos
1. Guardar el fixture y escribir los tests (tienen que fallar).
2. Implementar.
3. `pytest -q -x tests/test_algamar.py`, después `pipeline.py --pais mexico --empresa algamar`.
4. Validar contra la fuente real y completar `validation.md`.
5. `pytest -q` completo → `[x]` en el roadmap → commit `R16.4: ...`.

## ¿Cambia la constitución?
No.
