# R13.2 — INVE en Honduras, via Servigroup

> Roadmap: [R13.2](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
Roadmap 2026-11-20: “Honduras: verificar INVE vía Servigroup (FRiPPAK Fresh, PL, Raceway, BREED-S FRESH); el canal hondureño promociona FRiPPAK. Filtrar equipos y probióticos del catálogo regional.”

Honduras está fuera del alcance del resto de R13 (Ecuador ya está cerrado; R12.3 ya dejó verificado que el surtido hondureño por canal público no se debilita). No hay datos previos de INVE en Honduras que anular (R8.1/R11.1 no lo encontraron). Esta fase es de **verificación y registro**: acreditar el canal hondureño, las líneas de INVE que promociona y filtrar lo que no es alimento para camarón del catálogo.

## Requisitos
- **REQ-1:** Verificar y registrar que el canal hondureño — **Servigroup S. de R.L.**, entidad legal en Honduras (RTN 06019013599601, +504 9435-2281; instagram @servigrouphn) — promociona y vende INVE: “Frippak Fresh”, “Frippak PL FEEDS” (“PL”), “Frippak Raceway” y “BREED-S FRESH”, con las tallas y descripciones que el sitio publica (catálogo “Nutrición animal”, página 1). “Frippak Fresh” aparece con la ficha “FRiPPAK FRESH Gold es la nueva generación de dietas microencapsuladas”, tallas #1 CAR 5–30 µm, #2 CD 30–90 µm y #3 CD 90–150 µm (fixtures reales en `tests/fixtures/inve_servigroup_hn/`).
- **REQ-2:** Filtrar fuera del catálogo regional los productos que no son alimentos/suplementos para camarón y documentar los excluidos con su evidencia: **equipo** — “Magneta Sep-Art” (SEP-Art HandyMag de INVE Aquaculture, para la cosecha de quistes); **probásticos** — “Sanolife MIC”, “Sanolife PRO-2”, “Sanolife PRO-W” (Bacillus: colonización digestiva y óptima calidad del agua). Estas líneas quedan fuera del registro de esta fase.
- **REQ-3:** Registrar por línea verificada (ver `src/paises/honduras/README.md`): país = `honduras`; fabricante = **INVE** (“INVE Aquaculture”: confirmado por reedmariculture.com “INVE Aquaculture Products” y por el PDF académico “Frippak PL+150 … INVE Aquaculture”); distribuidor = Servigroup; URL de ficha (catálogo de Servigroup); datos publicados (tallas, descripción); pendientes (sin precios públicos, sin fecha de disponibilidad local, sin cifras de conversión, sin tallas por producto donde el sitio no las da).
- **REQ-4:** Contrastar al menos 3 productos con fuentes independientes (ver `validation.md`): Frippak PL+150 (PDF académico “Frippak PL+150 … INVE Aquaculture”), EG Artemia y Magneta Sep-Art (reedmariculture.com “INVE Aquaculture Products”).

## Fuera de alcance
- No crear filas nuevas en CSV/Excel (el registro es documentado en este feature, `src/paises/honduras/README.md` y `validation.md`).
- No contactar proveedores.
- Segunda cadena de fuentes: R13.3 (Nicaragua), R13.4 (Panamá), R13.5 (cobertura).

## Restricciones de la constitución que más pesan acá
- Vacío antes que inferir: tallas y descripciones solo las que publica Servigroup; lo que no se nombra queda vacío.
- Líneas verificadas con evidencia: cada una tiene URL de Servigroup y fuente externa corroborante.
- Filtrar equipos y probiósticos de las líneas verificadas (no se registran).
