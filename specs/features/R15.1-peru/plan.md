# R15.1 — Plan

## Archivos que se tocan
- `src/schema.py` — `peru` en `PAIS_VALUES`.
- `src/powerbi.py` — `peru` en `PAISES_CON_FUENTE`.
- `src/paises/peru/__init__.py`, `nicovita.py`, `README.md` — país nuevo con el motor compartido.
- `src/paises/_compartido/nicovita_scraper.py` — respaldo `r.jina.ai` ante captcha; orden de alias que evita el país repetido en el slug.
- `src/paises/_compartido/nicovita_parser.py` — slug sin país intermedio (`katal-peru-engorde` → `katal-engorde`).
- `src/netutil.py` — `r.jina.ai` en `PACED_HOSTS` (límite gratuito de 20 consultas por minuto).
- `src/fuentes.py` — sin cambios (Nicovita ya está en `EMPRESA_ORDER`).
- `ScraperCompetencia.spec` — `paises.peru`, `paises.peru.nicovita`.
- `tests/test_r15_1_peru.py` — un test por REQ; ajustes a `test_schema.py` y `test_powerbi_contrato.py`.
- `tests/fixtures/nicovita_peru/` — listado y 11 páginas reales (vía r.jina.ai, 2026-12-01) y la ficha `FT-NICOVITA-ORIGIN-CAMARON-PC-1.pdf`.

## Pasos
1. Guardar fixtures y escribir los tests (tienen que fallar).
2. Implementar.
3. `pytest -q -x tests/test_r15_1_peru.py`, después `pipeline.py --pais peru --empresa nicovita`.
4. Validar contra la fuente real y completar `validation.md`.
5. `pytest -q` completo → `[x]` en el roadmap → commit `R15.1: ...`.

## ¿Cambia la constitución?
Sí: `tech-stack.md` (valores de `pais`, `fuente_url` también en Perú, respaldo `r.jina.ai`) y `mission.md` (territorio Perú).
