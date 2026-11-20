# R13.4 — Plan

## Archivos que se tocan
- `tests/test_r13_4_panama.py` — tests nuevos (uno por REQ).
- `tests/fixtures/panama/` — fixtures live descargados el 2026-11-20: PDFs de MIDA (nacionales + PGA), catálogos de Prilabsa (Julio + Octubre), fichas de `productos.prilabsa.com` (Al022, Al007).
- `src/paises/panama/README.md` — sección R13.4.
- `specs/features/R13.4-panama/validation.md` — evidencias de la investigación.

## Pasos
1. Descargar fixtures LIVE (UA de navegador): PDFs de MIDA (`mida.gob.pa/wp-content/uploads/2026/01/Alimentos-registrados-en-PGA.pdf`, `mida.gob.pa/wp-content/uploads/2023/08/Alimentos-nacionales-vigentes-2026-1.pdf`), catálogos de Prilabsa (`prilabsa.com/assets/pdfs/CATALOGO PRODUCTOS JULIO/OCTUBRE PRILABSA.pdf`), fichas de `productos.prilabsa.com` (Al022, Al007).
2. Escribir los tests (pasan contra los fixtures reales).
3. Correr `pytest -q -x tests/test_r13_4_panama.py`.
4. Validar contra la fuente real y completar `validation.md` (≥3 productos contrastados: Zeigler vs Prilabsa + LinkedIn Zeigler; Excelente Camarón vs registros MIDA; AQUANASA/MATEMAX vs PDF vivo de MIDA).
5. `pytest -q` completo → marcar `[x]` en el roadmap → commit `R13.4: ...`.

## ¿Cambia la constitución?
No: investigación pura. Sin cambios a `mission.md` ni `tech-stack.md`. Sin publicar filas nuevas en `data/powerbi/panama/`.
