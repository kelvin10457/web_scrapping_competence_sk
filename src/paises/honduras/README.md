# Honduras

Fuente: **Nicovita** (`nicovita.py`, motor `_compartido`), nicovita.com `?pais=honduras`, 8 páginas únicas / 35 filas. Las fichas PDF se comparten con Ecuador.

- `nicovita-classic-honduras` se deduplica como alias de otra página con el mismo PDF.
- `nicovita-classic-organic-engorde-honduras` enlaza por error la ficha de Origin Orgánico: el scraper usa la de Classic Orgánico (`_PDF_CORREGIDO`, R4.2b) y la página queda como alias de `nicovita-classic-organic-honduras`.
- Aquaxcel/Cargill y BioMar: sin catálogo ni distribuidor público (`/productos/honduras/` = 404) → carga manual.
- Nicovita atiende **Nicaragua y Panamá desde Honduras**: no se copian filas a esos países (decisión del usuario 2026-10-20, ver `specs/decisiones.md`).


## Descubrimiento R8.1 (2026-11-09)

Buscado: registro público de alimentos para animales (SENASA) y catálogos de competidores de camarón.

| Fuente | URL | Qué trae | Formato | Login / captcha | Utilidad |
|---|---|---|---|---|---|
| Marco legal SENASA (acuerdos de registro de piensos, inscripción de establecimientos) | https://www.tsc.gob.hn/web/leyes/Acuerdo_SENASA-05-2018.pdf · https://www.tsc.gob.hn/web/leyes/Acuerdo-SENASA-001-2020.pdf | Reglas de registro y vigencia (2 años). **No es un listado de productos.** | PDF | No | Baja |
| Fichas Nicovita Honduras | https://nicovita.com/productos/nicovita-classic-honduras/ · https://nicovita.com/productos/nicovita-classic-organic-engorde-honduras/ | Producto, proteína mínima, grasa, formatos, enlace a ficha PDF | HTML + PDF | No | Alta (ya implementada, R2/R4) |
| Directorio de exportadores 2021 (SDE) | https://sde.gob.hn/wp-content/uploads/2021/08/Directorio-Exportadores-2021-final-1.pdf | Exportadores; Cargill aparece como exportador de harina de camarón, no como distribuidor | PDF | No | Baja |

**Resultado:** no aparece un registro público de SENASA con productos de alimento para camarón. Se buscó en búsqueda web (estándar y extendida) con términos de SENASA, registro de piensos y listado de productos. Competidores sin fuente pública: Skretting, BioMar y Cargill (Aquaxcel). **Nada que implementar en R8.2.** Nicovita Honduras ya está cubierta.

**Pendiente de verificar a mano:** un listado de piensos registrados en SENASA (portal) si existe; las fichas de Nicovita Honduras tienen unos 5–6 años (metadatos), conviene confirmarlas vigentes.

## Competidores nuevos R7.4 (2026-11-09)

Sin fuente técnica nueva. ALCON es marca de Cargill (cargill.com.hn), ya cubierto.

## Hatchery / competencia de Ignis e InVita, R11.1 (2026-11-09)

No apareció ningún distribuidor de alimentos de hatchery con ficha pública. Detalle en `specs/features/R11.1-hatchery/hallazgos.md`.

## Fuentes encontradas el 2026-11-19

**Aquafauna Bio-Marine** declara [distribución de sus alimentos en Honduras](https://aquafauna.com/about) e identifica a [Bio Larva Aquaculture S.A., Marcovia, Choluteca](https://aquafauna.com/distributors/honduras) como distribuidor. Las tres fichas siguientes son HTML público del fabricante. Los códigos y las tallas son verificables; el directorio no enumera qué códigos ofrece el distribuidor hondureño. Se puede solicitar el surtido concreto a Bio Larva (+504 9435-0577) antes de publicar.

| Ficha del fabricante | Variantes publicadas | Proteína publicada |
|---|---|---|
| [Micro-Mac](https://aquafauna.com/biomarine-micromac), dieta microencapsulada para larvas | Micro-Mac 30, ABM-99: 5–50 µm (0.005–0.05 mm); Micro-Mac 70, ABM-100: 50–100 µm (0.05–0.1 mm) | 56 % |
| [Bio-Marine / Economac](https://aquafauna.com/biomarine), dieta extruida/micronizada | Bio-Marine-1 a -5: 50–100, 100–200, 200–300, 300–500 y 500–800 µm | >54 %; es una cota, no una medición exacta |
| [Bio-Marine Premium Black](https://aquafauna.com/biomarine-premiumblack) | Bio-MarinePB-1 a -5: los mismos cinco rangos, con códigos distintos | >54 % |

**Aquafeed S.A. de C.V.** figura como proveedor de alimento balanceado para peces y camarones en el [directorio oficial de la Secretaría de Desarrollo Económico](https://pgice.sde.gob.hn/bd-exportadores/aquafeed-s-a-de-c-v/). No da nombres comerciales, % ni tallas. Contacto de catálogo: `erik.flores@aquafeedhn.com`. Pedir la línea de camarón que se vende **en Honduras**, separada de exportaciones y alimento para peces.

## R12.3 — Verificación del surtido hondureño (2026-11-20)

**Aquafauna: distribuidor confirmado; venta local confirmada para 0 de las 12 variantes.** El [directorio de Aquafauna](https://www.aquafauna.com/distributors/honduras) y la [página de productos de Bio Larva](https://biolarvaaquaculture.com/productos.html) coinciden en dirección y teléfono. La página local ofrece nauplios, postlarvas y camarón procesado. Sus tallas son conteos de camarones por libra o kilo, no calibres de alimento. Tampoco se encontró una oferta hondureña buscando por código y nombre junto con «Honduras», «Choluteca» y «Marcovia».

Referencias para cotejar con una lista o cotización fechada de Bio Larva. **Todos los nombres, códigos y calibres de la tabla son del fabricante**; la fuente hondureña no identifica ninguna de estas variantes.

| Nombre en ficha | Código de catálogo | Calibre (µm) |
|---|---|---:|
| [Micro-Mac](https://www.aquafauna.com/biomarine-micromac) 30 | ABM-99 | 5–50 |
| Micro-Mac 70 | ABM-100 | 50–100 |
| [Bio-Marine](https://www.aquafauna.com/biomarine), talla 1 | Bio-Marine-1 | 50–100 |
| Bio-Marine, talla 2 | Bio-Marine-2 | 100–200 |
| Bio-Marine, talla 3 | Bio-Marine-3 | 200–300 |
| Bio-Marine, talla 4 | Bio-Marine-4 | 300–500 |
| Bio-Marine, talla 5 | Bio-Marine-5 | 500–800 |
| [Bio-Marine Premium Black](https://www.aquafauna.com/biomarine-premiumblack), talla 1 | Bio-MarinePB-1 | 50–100 |
| Bio-Marine Premium Black, talla 2 | Bio-MarinePB-2 | 100–200 |
| Bio-Marine Premium Black, talla 3 | Bio-MarinePB-3 | 200–300 |
| Bio-Marine Premium Black, talla 4 | Bio-MarinePB-4 | 300–500 |
| Bio-Marine Premium Black, talla 5 | Bio-MarinePB-5 | 500–800 |

Sólo una lista o cotización local permitiría identificar cuáles de esos códigos vende Bio Larva. Un calibre compartido no identifica el producto: 50–100 µm figura en tres referencias distintas. Por decisión del usuario no se solicita confirmación comercial ni se publica ninguna de las 12 candidatas.

**Aquafeed: es la planta de Skretting Honduras.** Así la identifica el [comunicado de Skretting sobre la auditoría ASC](https://www.skretting.com/es-ec/noticias-e-historias/asc-honduras); la [lista de plantas del fabricante](https://www.skretting.com/en/this-is-skretting/company-facts) ubica en San Francisco de Yojoa la producción para camarón y tilapia. El [directorio de la SDE](https://pgice.sde.gob.hn/bd-exportadores/aquafeed-s-a-de-c-v/) sólo dice «alimento balanceado para peces y camarones»; el [sitio que enlaza](http://www.aquafeedhn.com) mostró una página de error. No se obtuvo un catálogo para venta interna con nombre, código y calibre. Aunque se obtuviera, no correspondería registrar la línea propia como competencia ([misión](../../../specs/mission.md)).


## R13.2 — INVE en Honduras, via Servigroup (2026-11-20)

Verificación del canal hondureño: **Servigroup S. de R.L.** (Honduras: Servigroup S. de R.L RTN: 06019013599601; instagram @servigrouphn) — el canal hondureño promociona FRiPPAK: en el catálogo “Nutrición animal” de Servigroup (11 productos) aparece “Frippak Fresh” con “FRiPPAK FRESH Gold es la nueva generación de dietas microencapsuladas…”.

Líneas de INVE verificadas en el catálogo de Servigroup (fixtures reales en `tests/fixtures/inve_servigroup_hn/`):

| Línea | Dato de Servisphere |
|---|---|
| Frippak Fresh | TAMAÑOS DISPONIBLES: #1 CAR (5-30 µm), #2 CD (30-90 µm), #3 CD (90-150 µm) |
| Frippak PL FEEDS (PL) | TAMAÑOS DISPONIBLES: PL + 150 ULTRA PL + 300 ULTRA |
| Frippak Raceway | Tamaños disponibles: RW+400 |
| BREED-S FRESH | dieta semi-húmeda para reproductores de camarón que proporciona hasta 70% de la ingesta diaria de materia seca del animal. Los regímenes de alimentación basados en BREED- |

Excluidas del catálogo regional (equipo y probióticos): product_magneta_sep_art.html — SEP-Art HandyMag de INVE Aquaculture; Sanolife MIC / PRO-2 / PRO-W (probásticos, Bacillus).

Fabricante: **INVE** (INVE Aquaculture — Naver AI-search “INVE Frippak”: https://reedmariculture.com/collections/inve-products). Distribuidor en Honduras: Servigroup (+504 9435-2281). Contraste de productos: `specs/features/R13.2-inve-honduras/validation.md` (≥3 productos: Frippak Fresh, Frippak PL FEEDS, Frippak Raceway, BREED-S FRESH).

Pendientes: precios públicos; firma comercial confirmada; tallas por producto donde el sitio no las da (Frippak Raceway RW+400; BREED-S FRESH sin tallas); etapas (ninguno nombra etapa; son feeds); ACV.

## Cobertura R13.5

Power BI contiene solo Nicovita (35 filas). Las cuatro líneas de INVE documentadas vía Servigroup no tienen fila. El directorio de Aquafauna acredita a Bio Larva como distribuidor, pero no identifica qué variantes vende. [Fuentes, alcance de SENASA y contraste por país](../../../specs/features/R13.5-cubrimiento-mercados/validation.md).

## ARECA (R17.2, 2026-12-02)

`--pais honduras --empresa areca`. ARECA (Vitali Alimentos, Guatemala) se vende en Honduras a través de la **Distribuidora ARECA Honduras** (Choluteca), según su [portada](https://areca.com.gt/). Si la portada deja de listarla, el scraper falla a propósito. Hay 12 filas: [Camarón (CHT)](https://www.areca.com.gt/producto-camaron-cht/) y [Camarón SHT](https://www.areca.com.gt/camaronsht/), de 25, 28, 30, 32, 35 y 40 %. La proteína sale del «Análisis proximal garantizado» de cada dieta, que es un PNG transparente leído con OCR después de componerlo sobre blanco. Las imágenes se emparejan con los títulos por orden. Todas las filas van como Pellet. Grain Meal/Grain Pellet quedan fuera porque no son dietas; IM, Plus, Premium y Camarón Max, porque no tienen ficha. [Validación](../../../specs/features/R17.2-areca/validation.md).
