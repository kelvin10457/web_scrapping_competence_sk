# R17.5 — Hatchery de R11 (Ecuador): Epicore

> Roadmap: [R17.5](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
R11.1 dejó cuatro rivales de InVita en hatchery sin filas en Ecuador: Cargill LiquaLife, INVE, Reed ARPods y Epicore. En R17.5 solo Epicore cumple la regla del usuario del 2026-12-02 (oficina en el país + ficha por producto). La [portada de Epicore](https://www.epicorebionetworks.com/) da «Latin American Operations: Epicore Ecuador S.A., Km. 11 Vía La Costa, Guayaquil» y enlaza fichas PDF en español, con «Registro Sanitario No: SCI-R…» y «Producto Veterinario de Uso Acuícola». Los otros tres se documentan en `validation.md` sin filas.

## Requisitos
- **REQ-1:** El scraper verifica que la portada siga nombrando a «Epicore Ecuador S.A.» en Guayaquil; si no, falla. Descubre en la portada las fichas de alimento (`EPIFEED-*`, `EPIBAL-O`, `EPICAP-O`, `EPI-ALGAE`) y deja fuera probióticos y enzimas (EPICIN, EPIZYM, EPILITE). Lee el PDF solo con el texto horizontal, porque la marca de agua rotada desordena el texto.
- **REQ-2:** Una fila por variante o tamaño publicado, 12 en total: Epifeed AR1 (50–125 µm); Epifeed LHF1 (30 µm) y LHF2 (85 µm); Epicap O de 5–50, 50–100, 100–200 y 200–300 µm; Epibal O 300, 500, 700 y 1000; y Epi-Algae. `tamano_pellet_mm` en mm (por ejemplo, «0.05-0.125» y «0.3»).
- **REQ-3:** `proteina_pct` = proteína mínima del ANÁLISIS GARANTIZADO. Si la tabla de composición da otro valor para la variante (columna de la variante; en Epi-Algae, «Producto húmedo»), se resuelve con `resolver_campo` (gana `garantizado`) y queda en `_conflictos.csv`.
- **REQ-4:** `tipo_presentacion` sale del subtítulo, pasado por `normalize_presentacion`: Líquido, Microencapsulado, Microextruido. Para Epi-Algae, «forma líquida» → Líquido. Etapas con `detectar_etapas` sobre el subtítulo (larva o post_larva; Epi-Algae queda vacía) y `_etapas_detectadas=True`. `empaque_kg` se llena solo si la sección PRESENTACIÓN trae un único valor en kg. `empresa` = «Epicore»; `fuente_url` = URL del PDF; `run()` registrado como `ecuador/epicore`.

## Fuera de alcance
- Cargill LiquaLife, INVE y Reed ARPods en Ecuador: sin ficha local (ver `validation.md`).
- INVE en Honduras vía Servigroup (R13.2): el distribuidor está acreditado, pero sus páginas solo dan tamaños, sin análisis. No es una ficha técnica.
- Probióticos y enzimas de Epicore.

## Restricciones de la constitución que más pesan acá
- Conflicto garantizado/composición → `resolver_campo` + `_conflictos.csv`.
- Vacío antes que inferir: empaque con dos presentaciones y la etapa de Epi-Algae.
