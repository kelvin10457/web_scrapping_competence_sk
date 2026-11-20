# R13.1 — Plan

## Archivos que se tocan
- `src/paises/mexico/`: fuente Bernaqua, parser y README. Reutilizar la descarga de tarjetas del mismo sitio de Api-Aba.
- Registro de fuentes y empaquetado; salidas de México y agregados afectados.
- `tests/test_bernaqua.py` y `tests/fixtures/bernaqua_mx/`: categoría y fichas mexicanas reales.

## Pasos
1. Guardar el fixture y escribir los tests (tienen que fallar).
2. Implementar.
3. Correr `pytest -q -x tests/test_bernaqua.py`, después `pipeline.py --pais mexico --empresa bernaqua`.
4. Validar contra la fuente real y completar `validation.md`.
5. `pytest -q` completo → marcar `[x]` en el roadmap → commit `R13.1: ...`.

## ¿Cambia la constitución?
No cambia el esquema ni el patrón de fuente por país. Se documenta en `tech-stack.md` el cotejo por huella cuando la única evidencia de especie es una foto de etiqueta.
