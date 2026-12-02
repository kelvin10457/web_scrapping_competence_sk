# R15.2 — Validación (cerrada 2026-12-02)

Fuente: **Prilabsa** (oficina y bodega en Chinandega) con las fichas técnicas PDF de `www.prilabsa.com`, por decisión del usuario del 2026-12-02 ([decisiones](../../decisiones.md)). Antes, dos rondas de búsqueda no encontraron otra fuente; el historial está al final.

## Requisitos
| REQ | Evidencia | Estado |
|---|---|---|
| REQ-1 | Portada → `assets/index-BpI85POO.js` → `assets/cotizacion-C7rYArnW.js`: 23 alimentos con PDF (AL001–AL024; EZ Mate, AL010, no tiene ficha). Test `test_req1_…` con los fixtures reales | Cumple |
| REQ-2 | 17 fichas con fabricante: 9 por el PDF, 3 por la descripción del sitio (Espirulina, EZ Artemia, Z Pro) y 5 por el catálogo (Advance Feed, EZ Artemia Ultra, Flake Negro de Artemia, Redi-Mate, ZM Feed). Quedan fuera, con aviso: EZ Larva Ultra (ninguna fuente nombra al fabricante) y los congelados sin marca (Artemia Adulta, Calamares, Krill, Mejillones). Test `test_req2_…` | Cumple |
| REQ-3 | 37 filas. MPs (AL017) queda fuera: su PDF dice "Documento en proceso de actualización". Tests `test_req3_…` (formatos de tamaño, ">", proteína) | Cumple |
| REQ-4 | `pipeline.py --pais nicaragua --empresa prilabsa` → `data/powerbi/nicaragua/Zeigler.xlsx` (26 filas), `Mackay Marine.xlsx` (7) y `Higashimaru.xlsx` (4), con `fuente_url` = PDF en las 37. Test `test_req4_…` | Cumple |

## Productos contrastados a mano con su PDF (2026-12-02)
| Producto (empresa) | PDF | En la ficha | En el Excel |
|---|---|---|---|
| Z PRO (Zeigler) | `AL022_Z_PRO_Microparticulados.pdf` | "Z PRO (Microparticulados)"; "150 / 250 / 350 Micrones"; "Proteína Cruda …(mínima) 44%"; "desde Zoea (Z) hasta Postlarval (PL)" | 3 filas, 0.15 / 0.25 / 0.35 mm, 44 %, Microparticulado, larva + post_larva, Hatchery |
| SHRIMP MEAL STARTER 55-15 (Zeigler) | `AL021_SHRIMP_MEAL_STARTER_55_15.pdf` | "Este producto de Zeigler Bros. Inc."; "<400 <600 600-850 / 850-1200 MICRAS"; "(mínima) 55%"; "DIETA PARA RACEWAYS Y PRE-CRÍA", "postlarva" | 4 filas, <0.4 / <0.6 / 0.6-0.85 / 0.85-1.2, 55 %, post_larva + precria, Nursery |
| P. VANNAMEI (Higashimaru) | `AL018_P_VANNAMEI_MICROPARTICULADO.pdf` | "HIGASHIMARU CO., LTD."; tabla "No. 0 … 30/50", "No. 1 … 80/130", "No. 2 … 200/300"; "(mínima) 52%"; Zoea hasta PL12 | 3 filas, #0 0.03-0.05 / #1 0.08-0.13 / #2 0.2-0.3, 52 %, larva + post_larva, Hatchery |
| MACKAY MARINE GOLD FEED (Mackay Marine) | `AL012_GOLD_FEED_Microparticulados.pdf` | "Aspecto … Microparticulado"; "Tamaño de partícula … <150, <250 y <350 μm"; "Proteína Cruda (mínimo).. 50%"; "Mysis y PL" | 3 filas, <0.15 / <0.25 / <0.35, 50 %, Microparticulado, larva + post_larva, Hatchery |

## Observaciones para el usuario
- **EZ ARTEMIA ULTRA: 12 % de proteína en base húmeda** (la ficha publica sólo ese valor, con humedad máxima de 73 %). Se toma tal cual (regla de valor único); no es comparable con las dietas secas. El catálogo de Ecuador trae dos valores y ahí queda vacío.
- **Larva Z-Plus y Larva AP 100:** la ficha suelta dice ">50" y ">100 MICRAS"; el catálogo regional dice "<50" y "<100". Se publica lo que dice la ficha (`>0.05`, sólo `particula_min_mm`). Regla nueva en `schema.parse_particula_range` y en `tech-stack.md`.
- **Advance Feed y ZM Feed:** sus fichas no publican el tamaño (en el catálogo sí aparece), así que queda vacío.
- **Pre-Mix PL Raceway:** se toma el renglón bajo "Tamaño de partículas" (0.4-0.6, 0.6-0.85 y 1 mm). Los renglones "MiniPellet de 1.5 mm" y "de 2 mm" no entran, porque describen partículas por libra.
- **"FLAKE NEGRO (Zeigler)":** ese es el título de la ficha AL003 (en el sitio, "Brine Shrimp Flake"). El paréntesis es el fabricante, no la presentación.

## Fuentes probadas antes de la decisión
### Ronda 1 (2026-12-01)
| Fuente | Qué hay | Por qué no alcanza |
|---|---|---|
| Nicovita `https://nicovita.com/categoria/camarones/?pais=nicaragua` (vía r.jina.ai, el sitio da captcha) | El selector de país incluye Nicaragua | 0 productos publicados (Perú, con el mismo motor, publica 11) |
| Prilabsa: catálogos JULIO 2026 / OCTUBRE 2025, `legacy.prilabsa.com/agencias`, API `productos.prilabsa.com/wp-json/wp/v2/productos` (105 productos, JSON) | Oficina y bodega en Chinandega (+505 2341 7152); dietas Zeigler, Mackay Marine, Higashimaru | Catálogo único para nueve países; la API no tiene campo de país ni disponibilidad. Oficina + catálogo regional |
| Zeigler `w.zeiglerfeed.com/where-to-buy/` (R13.3: "Nicaragua: Prilacentro S.A.") | Canal del fabricante en Nicaragua | Hoy sin respuesta (`zeiglerfeed.com/where-to-buy/` = 404); no nombra dietas |
| Megasupply: `megasupply.com` → enlace "Megasupply Nicaragua" = `www.megasupply.net` | `megasupply.net` es el sitio común de Costa Rica, El Salvador, Guatemala, Honduras, Nicaragua y Panamá (Wayback 2025-04-08: mismo enlace para los seis; contacto "Centro América" +504) | Catálogo regional; Cloudflare en vivo; `megasupplynicaragua.megasupply.net` está vacío (Wayback 2024); Facebook MegasupplyNic exige sesión |
| Servigroup `servigroups.com` | Tienda WooCommerce + entidad "Nicaragua: Servigroup S.A RUC J0310000354588" | Catálogo regional + razón social |
| Portal de transparencia de Honduras (IAIP), reportes de exportación de Salud Animal | Fragmentos indexados: 2019, "Nicovita Katal Camaron 35% … Nicaragua Vitapro Honduras" por El Guasaule; "BIO CAMARONINA 35% HP" de Cargill de Nicaragua hacia Honduras | `portalunico.iaip.gob.hn` exige verificación humana (Cloudflare + `/validar-humano/`, también en las copias de Wayback); `api.iaip.gob.hn` no conecta. Datos de 2019–2021 |
| Encuentra24 Nicaragua (clasificados) | — | Cloudflare (también vía r.jina.ai) |
| Facebook Prilabsa Nicaragua / Megasupply Nicaragua | — | Exige sesión |
| Aquaxcel `/productos/nicaragua/`, BioMar `/es/nicaragua`, Cargill `/worldwide/nicaragua-en` | — | 404 / 404 / 403; Cargill describe sólo su negocio avícola |
| Búsqueda web (Vitapro/Nicovita Chinandega, Cargill Nicaragua, nicaraguacompra, tiendas agropecuarias) | Noticias de mercado (Confidencial 2024: las granjas compran el alimento en Honduras) | Ninguna fuente nombra una dieta con su oferta en Nicaragua |

### Ronda 2 (2026-12-02)
| Fuente | Qué hay | Por qué no alcanza |
|---|---|---|
| Nicovita `?pais=nicaragua` con el motor de R15.1 (`nicovita_scraper.fetch`) | Página real (título "Alimento balanceado para camarones » Nicovita", sin captcha de Radware) | 0 enlaces `/productos/`; Honduras y Perú, en la misma corrida, dan 11 cada uno |
| Cargill Aqua Nutrition (CQN) / Purina: búsqueda de marca y catálogo | Planta de alimento para camarón de Cargill de Nicaragua S.A. con BAP (thefishsite, informes de sostenibilidad 2017–2018, E&N 2017) | Ningún sitio de Cargill publica dietas para camarón en Nicaragua; las marcas de nutrición animal que nombra en el país son de mascotas |
| Seafood Watch, *Whiteleg shrimp Nicaragua* (PDF) | Productores de alimento en el país: Purina-Cargill, Nicovita-Vitapro, Diamasa-Skretting | Informe de terceros, sin nombres de dietas; Skretting está fuera de alcance |
| Vitapro–Empacadora San Lorenzo (newsinamerica 2025, hatcheryfm) | Acuerdo de suministro 2025–2026 | Nota de prensa, no nombra dietas |
| Italcol (Aquacamarón), Yorba, Paymar | Catálogos con dietas de 35 % | Colombia/México; sin distribuidor ni oferta en Nicaragua |
| Búsquedas de precios o catálogos ("Camaronina", "precio quintal Chinandega", Encuentra24 + Nicovita, lista de precios Prilabsa) | — | Sin resultados comerciales; Encuentra24 sólo devuelve anuncios ajenos |
| Bases de embarques (Panjiva, ImportGenius, Trademo, Tridge) | Importadores nicaragüenses | Productos y consignatarios tras pago; excluidas por la regla de no usar servicios pagos |

## Resultado
`pytest -q` en verde al cierre (ver commit R15.2).
