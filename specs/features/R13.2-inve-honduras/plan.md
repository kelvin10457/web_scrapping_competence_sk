# R13.2 — Plan

## Archivos que se tocan
- `specs/features/R13.2-inve-honduras/requirements.md`, `plan.md`, `validation.md` — spec SDD.
- `src/paises/honduras/README.md` — registro del descubrimiento (sección R13.2).
- `tests/test_inve_servigroup_hn.py` + `tests/fixtures/inve_servigroup_hn/` — un test por REQ sobre páginas reales descargadas de Servigroup (sin red al correr pytest).

## Pasos
1. Fixtures reales (descargados el 2026-11-20): categoría Nutrición animal pág. 1 y pág. 2, la ficha de cada producto (Frippak Fresh, Frippak PL FEEDS, Frippak Raceway, Breed-S FRESH, EG Artemia, Epac BLACK, Lansy Shrimp Flake, Magneta Sep-Art, Sanolife MIC/PRO-2/PRO-W), categoría Equipos para proceso de camarón y el PDF académico “Frippak PL+150 … INVE Aquaculture” (semanticscholar).
2. Escribir los tests (un por REQ; tienen que fallar antes de verificar).
3. Verificar contra las fuentes reales y completar `validation.md` (contraste de ≥3 productos).
4. `pytest -q` completo verde.
5. Marcar `[x]` en el roadmap → commit `R13.2: ...`.

## ¿Cambia la constitución?
No. No hay cambio de esquema, parsers ni datos nuevos.
