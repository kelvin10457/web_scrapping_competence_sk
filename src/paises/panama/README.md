# Panamá

**Fuentes automatizadas:** NasaFeed (R8.10), Italcol (R8.11) y Farallon Aquaculture vía Sea Technology (R12.2).

Los productos se cargan a mano desde la GUI (campo `pais` = `panama`) o en `data/competencia_human.xlsx`. **No se duplican filas de otros países.**


## Descubrimiento R8.5 (2026-11-09)

Buscado: registro público de alimentos para animales (MIDA / APA) y catálogos de competidores de camarón.

| Fuente | URL | Qué trae | Formato | Login / captcha | Utilidad |
|---|---|---|---|---|---|
| Resolución APA 2021 sobre registro sanitario de alimentos para animales (Sistema Integrado de Trámite) | https://www.gacetaoficial.gob.pa/pdfTemp/29545/91672.pdf | Procedimiento de registro. **No es un listado de productos.** | PDF | Sí (el trámite va por plataforma) | Baja |
| Nicovita camarones (catálogo de la marca) | https://nicovita.com/categoria/camarones/ | Presentaciones peletizadas, microesferizadas y micro extruidas. Sin distribuidor en Panamá | Web | No | Media (sin Panamá en la página; no duplicar) |
| Italcol (AQUAMARÓN 35, Colombia) | https://italcol.com/producto/camaron-levante/ | Ficha de levante y finalización, 1 a 13 g. Declara presencia en Panamá | Web | No | Baja (fabricante colombiano, sin catálogo de distribución en Panamá) |

**Resultado:** no aparece un listado público de alimentos para camarón registrados en APA ni en MIDA. El único registro que menciona camarón es una lista de exportación de plantas extranjeras, que no sirve de catálogo. **Nada que implementar en R8.6.** Se carga a mano (R8.7).

**Actualización R8.8/R8.9 (2026-11-09):** MIDA/DINASA sí publica dos PDF de alimentos registrados (nacional y PGA; bajan solo con User-Agent de navegador). Desde R8.9 entran a `data/registros_oficiales.csv` como `fuente=mida`: 5 registros de camarón vigentes (AQUANASA 25/30/35 de Nutrición Animal, EXCELLENT CAMARÓN de Avícola Grecia, MATEMAX de Farallon Aquaculture). Sin proteína ni tamaño: no crean filas en el Excel.

## Competidores nuevos R7.4 (2026-11-09)

| Empresa | Marca | Fuente | Datos | Acceso | Utilidad |
|---|---|---|---|---|---|
| Nutrición Animal S.A. (NasaFeed) | Aquanasa Línea Premium | **Implementado (R8.10)**: `nasafeed.py`. Ficha PDF; si nasafeed.com no responde, usa la copia de Wayback (2024-08-30) | 3 filas `AQUANASA 25/30/35` (nombre del registro MIDA), 45.36 kg, Pellet, post larva a cosecha. Tamaño vacío: 1.4 y 2.4 mm sin asignar a cada proteína | El sitio da timeout (2026-11-09); Wayback responde | Alta |
| Avícola Grecia | Excellent Camarón | Solo registro MIDA | — | Sin sitio | Baja |
| Italcol (Colombia) | AQUACAMARON 35 | **Implementado (R8.11)**: `italcol.py`, italcol.com/producto/camaron-levante/ | 1 fila: 35 % de proteína, engorde ("hasta peso de cosecha") | 200 con UA de navegador | Media |

## Hatchery / competencia de Ignis e InVita, R11.1 (2026-11-09)

No apareció ningún distribuidor de alimentos de hatchery con ficha pública. Detalle en `specs/features/R11.1-hatchery/hallazgos.md`.

## R13.4 (2026-11-20)

Verificación del surtido panameño vía fuentes públicas. Investigación: sin scraping, sin publicación de filas nuevas (`data/powerbi/panama/` sin cambios). Fixtures: `tests/fixtures/panama/` (descargados LIVE el 2026-11-20). Tests: `tests/test_r13_4_panama.py`. Detalle: `specs/features/R13.4-panama/`.

### Zeigler — surtido en Panamá acreditado vía Prilabsa Panamá
- **Prilabsa Panama, S.A.** activa: Dunsguide (id 16, fundada el 1 ene 2017); oficina en **Panapark Free Zone, Vía Panamericana, Corregimiento Pacora, Galeras 11 y 12** — bloque PANAMÁ del catálogo Octubre de Prilabsa (`tests/fixtures/panama/CATALOGO_PRODUCTOS_OCTUBRE_PRILABSA_2025.pdf`, +507 636 01820); Instagram ("Visítanos en #Panamá en Panamark Free Zone..."); LinkedIn Prilabsa.
- **Zeigler es distribuidor exclusivo de Prilabsa**: anuncio de Zeigler ("The launch took place at the Puerto Lucía Yacht Club in Salinas on May 8 and was sponsored by Prilabsa, exclusive distributor of Zeigler Bros., Inc."); LinkedIn Zeigler (nov 2026): "Connecting with Our Customers in #Panamá 🦐🇵🇦 Zeigler's Diego Flores recently had the opportunity to visit key hatcheries across Panama, alongside our valued distributor...".
- **Productos de Zeigler listados por Prilabsa**: fichas DDG `productos.prilabsa.com` (Al022: "Dieta premium desarrollada por Zeigler Bros. Inc. (EE. U.S.), formulada específicamente para la alimentación de camarones desde la fase Zoea (Z) hasta Postlarval (PL)..."; Al007: "Dieta líquida microencapsulada formulada por Zeigler Bros. Inc. (EE. U.S.)..."); catálogo Octubre de Prilabsa: LARVA Z - PLUS, LARVA AP 100, EZ ARTEMIA ULTRA, EZ LARVA, SHRUM... SHRIMP MEAL STARTER 55-15, "30 a 45 días de cultivo, ZEIGLER crea el PRE-MIX SHRIMP PL" (REQ-1).

### Excelente Camarón (Avícola Grecia)
- **Registro MIDA vigente (fuente vivo): RA-2447-23 — EXCELLENT CAMARÓN**, clasificación ALIMENTO BALANCEADO, **AVÍCOLA GRECIA, S.A.**, vigencia **2028-04-10**. Verificado contra `tests/fixtures/panama/Alimentos-nacionales-vigentes-2026-1_live.pdf` (idéntico al PDF de R8.9: `tests/fixtures/mida/Alimentos-nacionales-vigentes-2026-1.pdf`). (REQ-2)
- Avícola Grecia S.A.: empresa agroindustrial veragüense (Grupo Athanasiadis Ramos; DDG: paginasamarillas, cybo, nexdu, EMIS, PANAMA Emprende — RUC 8837 98-91084, ubicación Veraguas Santiago, Oper. de 10/01/84, DGPE/Cile; línea "Camarones La Corosita", finca de 450 ha / 50 lagos).
- **Ficha/oferta comercial: no se encontró** en fuentes públicas (catálogos de Prilabsa: 0 menciones; PGA vivo: 0 menciones; sitio de Avícola Grecia no responde, HTTP 500). Candidato documentado, sin fila (REQ-3).

## Fuentes encontradas el 2026-11-19

**MateMAX (R12.2, `--pais panama --empresa farallon`).** La [ficha comercial de Sea Technology](https://seatechpanama.com/matemax/) describe un alimento **extruido semihúmedo** para **reproductores de camarón en maduración**. Las cajas de 1 y 2 kg y los baldes de 10 kg son empaques de un solo producto. No se publican porcentaje de proteína ni calibre: ambos quedan vacíos. El [registro MIDA/PGA](https://mida.gob.pa/wp-content/uploads/2026/01/Alimentos-registrados-en-PGA.pdf) acredita al titular **Farallon Aquaculture**, RA-2550-25, vigente hasta el 2030-12-09. Se publica una fila en `data/powerbi/panama/Farallon Aquaculture.xlsx`.

**Excellent Camarón**, de **Avícola Grecia**, consta en el [listado nacional MIDA](https://mida.gob.pa/documentos/alimentos-registrados/) con registro RA-2447-23 (hasta 2028-04-10). No se encontró ficha técnica en esta revisión. Usar ese número para solicitar la etiqueta aprobada o un catálogo del titular con proteína, diámetro y etapa; sigue siendo evidencia de registro, no una fuente de esos valores.

## Cobertura R13.5

Power BI contiene cinco filas: tres AQUANASA, una AQUACAMARON 35 y una MateMAX. No son las mismas cinco entradas del registro MIDA: EXCELLENT CAMARÓN está en el registro, no en los libros. Tampoco hay libro de Zeigler; el catálogo regional de Prilabsa no demuestra disponibilidad de cada referencia en Panamá. [Cruce por producto y vigencias](../../../specs/features/R13.5-cubrimiento-mercados/validation.md).
