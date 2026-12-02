# R17.1 — Plan

## Archivos que se tocan
- `src/paises/mexico/ary_scraper.py`, `ary_parser.py`, `ary.py` — módulo nuevo
- `src/paises/mexico/__init__.py`, `src/fuentes.py` — registro de `ary`
- `tests/test_ary.py` — un test por REQ
- `tests/fixtures/ary_mx/` — las dos páginas y las tres fichas, descargadas el 2026-12-02
- `src/paises/mexico/README.md` — fuente nueva

## Pasos
1. Guardar el fixture y escribir los tests (tienen que fallar).
2. Implementar.
3. `pytest -q -x tests/test_ary.py`, después `pipeline.py --pais mexico --empresa ary`.
4. Validar ≥3 productos contra la fuente y completar `validation.md`.
5. `[x]` en el roadmap (y nota en R16.5) → commit `R17.1: ...`.

## ¿Cambia la constitución?
Sí, poco: `tech-stack.md` suma el patrón «enlaces permanentes de WordPress rotos → `/?pagename=<slug>`».
