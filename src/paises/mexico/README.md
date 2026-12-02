# México

Salida: `data/processed/mexico/`.

| Empresa | Módulo | Fuente | Estado |
|---|---|---|---|
| Nicovita | `nicovita.py` → `_compartido` | nicovita.com `?pais=mexico` + PDF | 26 filas |
| Aquaxcel (Cargill) | `aquaxcel.py` → `_compartido` | aquaxcel.com/productos/mexico | ok (14 filas, sin empaque; el sitio repite "Advance 35%" bajo `active`) |
| Vimifos | `vimifos.py` | vimifos.com/categoria/camaron → `/producto/<slug>` (tabla por línea) | ok (21 filas). Micras→mm; una celda con varias proteínas se separa en una fila por SKU (R2.2) |
| Api-Aba | `apiaba.py` | acuacultura.com.mx/productos-especies/camarones/ | ok (3 filas). Dorado 35%: título 35 vs análisis 40 → 35 con la regla `coincidencia`, registrado en `_conflictos.csv` (R2.3) |
| Nutrimar | `nutrimar.py` | nutrimar.mx (listado en grupoacuicolamexicano.com.mx/nutrimar) | ok (19 filas: `empresa` = Zeigler 13 / Nutrimar 6). Fichas PDF (pdfplumber) e imagen (OCR de HAID). Intensivo sin ficha → proteína `null` (R2.4) |

Descartadas: **Purina** (nutrimentospurina.com solo tilapia/bagre/trucha), **Azteca** (aztecamexico.mx es avícola), **ADM** (sin catálogo público).

## Competidores nuevos R7.4 (2026-11-09)

Research con Codex; acceso comprobado con `requests` solo donde dice "verificado". Implementar cada uno es una fase aparte.

| Empresa | Marca | Fuente | Datos | Acceso | Utilidad |
|---|---|---|---|---|---|
| Alimentos de Alta Calidad El Pedregal | Silver Cup | **Implementado (R7.5)**: `elpedregal.py`. Catálogo actual en 5 imágenes de los modales de `el-pedregal.com/alimento/crustaceos` (OCR) + tabla HTML `?t=mp` (migajas post-larva). `?t=ep` tiene nombres viejos; `?t=p` y `?t=e` dicen "(NO)" y no se enlazan: no se usan | Microtek (micropartículas µm y micropelets extruidos), Minipelet, Engorda Extruido 2.1 mm; proteína y uso por producto. 36 SKU | Verificado 2026-11-09: 200 con UA de navegador | **Alta** |
| Nueva Tecnología en Alimentación (Grupo Nutec) | AQUATEC | **Implementado (R7.6)**: `aquatec.py`, vía el distribuidor `nutrimentos.com.mx/acuicultura_1` (una página). 3 fichas completas (Performance, HD, Estándar) + 10 variantes con texto de plantilla | 11 SKU. Ficha: proteína del análisis, saco 25 kg. Variante: solo % y mm del nombre (no hereda) | Certificado SSL inválido: se acepta solo para ese dominio (decisión del usuario 2026-11-09); 200 con UA de navegador | **Alta** |
| BioBlue / Grupo NU3 (Multiservicios 2001 sin confirmar) | SKILLA 4008, 3505 | **Implementado (R7.8)**: `skilla.py`, bioblue.com/skilla/ | 4 filas (código × diámetro). Tamaño por OCR del pie de cada foto; etapa del rótulo (Inicio/Pre-engorda/Engorda); proteína no publicada | 200 con UA de navegador | Media |
| ProAqua (distribuidor): Epicore, Biogrow y Reed Mariculture | Epifeed MBF/LHF, Epibal, Biogrow Formula 1–4, Biogrow XT ultra; Instant Algae y LPB | **Implementado (R7.9 + R11.3)**: `proaqua.py`, categorías proaqua.mx/camaron/ (3 páginas) y /reed-mariculture/ (1 página), filtradas | 17 filas (12 formulados + 5 Reed): proteína, micras→mm, empaque solo en kg; etapas del texto propio | 200 con UA de navegador | Media |
| Alimentos Oromar | — | Sin sitio encontrado | — | — | Baja |

- **Nutrición Marina = Nutrimar** (grupoacuicolamexicano.com.mx/nutrimar). Ya cubierto.
- **Malta Texo = Apicamarón/Api-Aba (ADM).** Ya cubierto; su sitio ADM da 403.

## Hatchery / competencia de Ignis e InVita, R11.1 (2026-11-09)

ProAqua `/reed-mariculture/` aporta cinco filas de Reed Mariculture (R11.3): Instant Algae Isochrysis 1800, Tetraselmis 3600, TW 1200, TP 1800 y LPB Frozen Shellfish Diet. Se seleccionan por su aplicación publicada para camarón. Quedan fuera N-Rich (enriquecedores de rotífero), Rotigrow, RotiGreen, Nanno, Rot-Diet, Shelfish Diet 1800 y accesorios. El tamaño celular se convierte de µm a mm tomando la primera dimensión; Isochrysis y Tetraselmis quedan sin tamaño. Solo LPB publica proteína (52%). El empaque en litros queda vacío. Las etapas y la tecnología se detectan sobre el párrafo propio de Instant Algae o la sección Camarón de Aplicaciones en LPB, excluyendo introducción genérica, aplicaciones para bivalvos y tablas de dosis. ARPods no aparece.
## Bernaqua (R13.1)

`--pais mexico --empresa bernaqua`. El [listado de ADM/Malta Texo](https://www.acuacultura.com.mx/productos-marcas/bernaqua/) es independiente del listado ApiCamarón. De nueve fichas, ocho acreditan alimentación de camarón: Caviar Nature, MeM Camarón, Vitellus, Royal Seafood, Royal Caviar, MeM Nature, Royal Oyster y BioSpheres. Se publican 11 filas: BioSpheres tiene cuatro calibres. Los empaques alternativos no crean filas.

Artemia Cysts copia el texto y el PDF de BioSpheres: no acredita su uso propio. Para MeM Nature la prueba está en el rótulo de la cubeta, verificado por huella de imagen. [Validación por producto y discrepancia PL 50/150](../../../specs/features/R13.1-bernaqua-mexico/validation.md).

## Cobertura R13.5

Power BI contiene 162 filas en 13 libros, incluidas 14 de Cargill/Aquaxcel y 11 de Bernaqua. La anotación histórica «Azteca es avícola» no describe el [catálogo de Nutrimentos Acuícolas Azteca](https://aztecamexico.mx/planta-de-produccion/): ofrece Iniciador, Crecimiento y Engorde Premium para camarón. Ninguna figura bajo Azteca en la salida mexicana. [Cruce con SENASICA y pendientes](../../../specs/features/R13.5-cubrimiento-mercados/validation.md).

## Yorba (R16.1)

`--pais mexico --empresa yorba`. [Página de productos](https://yorbaalimentosbalanceados.com/servicios-y-productos.html) de Yorba Alimentos Balanceados (Culiacán): Migaja Estándar/Plus y Micropellet Estándar/Plus, una fila por % de proteína (14 filas). Migaja Estándar repite «40%»: queda una fila. No publica tamaño, saco ni etapa. Diatosil (producto para el estanque) y Pulido/Cascarilla de arroz no entran. «Migaja» y «Micropellet» no están en la lista oficial de `tipo_presentacion`: los avisa `presentaciones_nuevas.csv`. [Validación](../../../specs/features/R16.1-yorba/validation.md).

## Nutrimentos Acuícolas Azteca (R16.2)

`--pais mexico --empresa azteca`. [Página de la planta](https://aztecamexico.mx/planta-de-produccion/) (Tlaquepaque, Jalisco): Alimento Iniciador (40 %, saco 25 kg), Crecimiento (35 %, 40 kg) y Engorde Premium (sin %, 40 kg). Solo cuenta la grilla bajo «Nuestras Versiones de Alimento»: las tarjetas del proceso usan la misma clase. Etapas con `detectar_etapas` sobre cada tarjeta. [Validación](../../../specs/features/R16.2-azteca/validation.md).

## Megasupply vía Acuaequipos (R16.3)

`--pais mexico --empresa megasupply`. [Catálogo PDF 2024 de Acuaequipos](https://acuaequipos.mx/catalogos/Catalogo_66eb401750328_18092024.pdf) (distribuidor en Cd. Obregón), pp. 18–24: MegaSphe (6 calibres), MegaFlake, MEGATURE-M y MegaLikuid A/B/C, 11 filas. `empresa` = «Megasupply», como en Ecuador; Acuaequipos solo aparece en `fuente_url` (con `#page=N`). Las páginas se reconocen por su texto. La proteína de MegaLikuid es en peso húmedo, como en Ecuador; su empaque (botella de 1 litro) queda vacío. El PDF pesa 46 MB: el fixture solo tiene las 7 páginas. [Validación](../../../specs/features/R16.3-megasupply/validation.md).

## AlgaMar / Kelproducts (R16.4)

`--pais mexico --empresa algamar`. Algas Marinas, S. A. (Ensenada). La [página acuícola](https://kelproducts-eng.com/aquacultural) y sus PDF dan 403 (desafío anti-bot): la página se lee con `r.jina.ai` y la [ficha técnica de Algamaron](https://www.kelproducts-eng.com/_files/ugd/26c86c_1cbfe3cd164b456a8203937aa6429dd9.pdf) (PDF de imagen, OCR) se baja de `26c86c.filesusr.com`. Si la página deja de enlazar esa ficha, el scraper falla a propósito. Hay 2 filas, Micropellet 30/35 y Pellet 30/35, extruidas y en saco de 25 kg. La proteína queda vacía porque la ficha da un rango, 25–35 %. [Validación](../../../specs/features/R16.4-algamar/validation.md).

## ARY Agroindustrial (R17.1)

`--pais mexico --empresa ary`. ARY Agroindustrial (Grupo Río Yaqui, Cd. Obregón). Los enlaces permanentes `/cultivo-semi-intensivo/` y `/cultivo-intensivo/` dan 404 porque el `.htaccess` está roto, pero WordPress responde a [`/?pagename=cultivo-semi-intensivo`](https://aryagroindustrial.com/?pagename=cultivo-semi-intensivo) y [`/?pagename=cultivo-intensivo`](https://aryagroindustrial.com/?pagename=cultivo-intensivo). Hay una fila por pestaña «Camarón NN/G»: 6 en semi intensivo y 5 en intensivo, con la proteína mínima y saco de 25 kg. La ficha PDF de cada pestaña se usa solo si su nombre lleva la misma relación NN/G, porque varias enlazan por error la del 40/9 Starter. De las fichas salen el tamaño y la presentación de 40/9, 35/8 y 35/7 (semi intensivo). [Validación](../../../specs/features/R17.1-ary/validation.md).
