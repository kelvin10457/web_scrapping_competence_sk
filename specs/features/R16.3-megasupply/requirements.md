# R16.3 — Mega-Supply vía Acuaequipos (México)

> Roadmap: [R16.3](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
Acuaequipos (Cd. Obregón, Sonora) distribuye en México los alimentos de Mega-Supply y publica sus fichas en el [catálogo PDF 2024](https://acuaequipos.mx/catalogos/Catalogo_66eb401750328_18092024.pdf), pp. 18–24 del PDF: MegaSphe, MegaFlake, MEGATURE-M (el índice dice «Mega Turem») y MegaLikuid A/B/C. Hoy no hay filas de Mega-Supply en México.

**Corrección de la spec:** `empresa` = «Megasupply», la grafía que ya usa Ecuador (`paises/ecuador/megasupply`, `Megasupply.xlsx`), para que Power BI no muestre al mismo fabricante con dos nombres. Acuaequipos va solo en `fuente_url`.

## Requisitos
- **REQ-1:** El parser asigna cada página al producto por su texto (no por número fijo) y genera 11 filas: MegaSphe una por calibre de «TAMAÑOS DISPONIBLES» (6), MegaFlake, MEGATURE-M y MegaLikuid A, B y C.
- **REQ-2:** `proteina_pct` = primer % tras «Proteína [min.]» o «ANÁLISIS GARANTIZADO» (MegaSphe 55, MegaFlake 45, MEGATURE-M 45); en MegaLikuid, el primer valor de la tabla en peso húmedo (A 6,5; B 6,5; C 8,5), como en Ecuador.
- **REQ-3:** `tamano_pellet_mm` en mm desde µm (MegaSphe por calibre; MegaLikuid A 0.005-0.05, B 0.05-0.12, C 0.12-0.4); MegaFlake y MEGATURE-M vacío. `empaque_kg` desde la ficha: MegaSphe según los envases de su calibre (75-100 y 100-150 → 1; 150-250 → 3; 250-350 → 3,10,12,20; 350-500 y 500-800 → 10,12,20), MegaFlake 5,7,9,10, MEGATURE-M 10,20; MegaLikuid vacío (se vende en litros).
- **REQ-4:** `tipo_presentacion`: MegaSphe Microextruido («micro extrusión»), MegaFlake «Hojuela» (fuera de la lista oficial: lo avisa R3.4), MEGATURE-M Pellet, MegaLikuid Líquido. Etapas con `detectar_etapas` sobre el texto de la ficha. `empresa` = «Megasupply»; `fuente_url` = URL del PDF + `#page=N` de la primera página de la ficha.
- **REQ-5:** `run()` registrado en `paises.mexico.FUENTES` como `megasupply`.

## Fuera de alcance
- Etapa por calibre a partir de la tabla de alimentación (se usa el texto de la ficha completo, como Prilabsa).
- Productos de otras marcas del catálogo.

## Restricciones de la constitución que más pesan acá
- Vacío antes que inferir (litros no son kg).
- `empresa` = fabricante.
