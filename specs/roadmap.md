# Roadmap

> **Orden de implementación de alto nivel.** Cada fase es chica: un cambio, sus tests y **un commit** (`<ID>: ...`). Se hacen en orden; no se empieza una fase sin cerrar la anterior, salvo que diga "en paralelo".
> Al empezar una fase se crea `specs/features/<ID>-<slug>/` a partir de `_plantilla/`. Este archivo es el **único** lugar donde se marca el estado.
> Estados: `[ ]` pendiente · `[~]` en curso · `[x]` cerrada · `[?]` espera una decisión del usuario · `[-]` descartada

## Hecho (resumen)

- [x] **Fase 1 — Ecuador** (sep. 2026): Nicovita, HAID, Aquaxcel, BioMar (vía Agrizon) y Agripac. Detalle en `docs/historico/PLAN.md`.
- [x] **Ronda 1 — Regional** (oct. 2026): columna `pais`, código por país, México (Nicovita, Aquaxcel, Vimifos, Api-Aba, Nutrimar). Detalle en `docs/historico/PLAN_REGIONAL.md`.
- [x] **Ronda 2 — Calidad de datos** (2026-10-20): registro de conflictos, Vimifos multiproteína ([spec](features/R2.2-vimifos-multiproteina/)), Api-Aba, Nutrimar con fichas, registros oficiales y GUI unificada con el CLI. Detalle en `docs/historico/RONDA2_REGIONAL.md`.

---

## R3 — Esquema nuevo (el script genera las columnas de Power BI)

Objetivo: que el CSV interno ya tenga las columnas y los nombres del Excel de Power BI, normalizados desde el origen.

- [x] **R3.1** Renombrar `producto_salud` → `es_producto_de_salud` en todo el código (schema, parsers, merge_human, GUI, tests, baseline de Ecuador). Sin cambios de lógica.
- [x] **R3.2** `schema.normalize_presentacion(texto)` con la lista oficial (`Pelletizado` → `Pellet`). Lo desconocido se devuelve tal cual. Solo la función y sus tests.
- [x] **R3.3** Los parsers usan `normalize_presentacion` al extraer: `detect_tecnologia`, Agripac y Agrizon. Se regenera Ecuador y se compara con el baseline.
- [x] **R3.4** Aviso de presentaciones desconocidas: resumen al final del CLI + `data/presentaciones_nuevas.csv` (pais, empresa, producto, valor, url).
- [x] **R3.5** Agregar las 5 columnas `etapa_*` (booleanas), derivadas por ahora del `etapa_competidor` actual. Es un paso puente: todavía marca una sola etapa por fila.
- [x] **R3.6** `etapa_skt` con la regla nueva: más de 1.6 mm → Grower (cierra el hueco de 1.6–1.8 mm y deja de depender de `tipo_presentacion`); rango → mínimo; sin tamaño → etapa del competidor como respaldo.
- [x] **R3.7** `proteina_pct` siempre numérico decimal (`37.5`), con un test que lo verifique en todas las fuentes.

## R4 — Etapas múltiples en el origen (una fase por empresa)

Objetivo: que cada parser marque **todas** las etapas que declara la fuente (por ejemplo, Térap: precria + engorde), en vez de dejar vacío cuando hay más de una.

- [x] **R4.1** `schema.detectar_etapas(texto) -> set` (función compartida + tests) y columna `etapa_post_larva`
- [x] **R4.2** Nicovita
- [x] **R4.2b** Nicovita Classic Orgánico Engorde (Honduras): usar su ficha real (el sitio enlaza la de Origin Orgánico)
- [x] **R4.3** HAID
- [x] **R4.4** Aquaxcel
- [x] **R4.5** Agrizon (BioMar)
- [x] **R4.6** Agripac
- [x] **R4.7** Vimifos (codex)
- [x] **R4.8** Api-Aba (codex)
- [x] **R4.9** Nutrimar (codex)
- [x] **R4.10** Quitar `etapa_competidor` (ya reemplazada por los booleanos). Se actualizan merge_human y el baseline.

## R5 — Excel para Power BI

- [x] **R5.1** `pipeline` escribe `data/powerbi/<pais>/<empresa>.xlsx`: selección de columnas con tipos fijos (booleano, decimal, texto). Sin transformaciones.
- [x] **R5.2** Incluir las filas cargadas a mano (`competencia_human.xlsx`) en el Excel de su país y empresa.
- [x] **R5.3** Test de contrato: todos los Excel tienen exactamente las mismas columnas, en el mismo orden y con los mismos tipos. Así Power BI los puede unir sin errores.
- [x] **R5.4** Guía `docs/powerbi.md` (1 página): cómo unir los Excel de `data/powerbi/` desde una carpeta y cómo despivotar las 5 columnas `etapa_*` para graficar por etapa. Incluye la advertencia de que un producto con varias etapas se cuenta una vez en cada una.

## R6 — Nicovita reactivada, rápida y con cuidado

- [x] **R6.1** Presupuesto de tiempo (acordado con el usuario): medir una corrida en frío. Límite: **≤3 min por país** y segundos con caché. Pausas aleatorias más cortas, y la pausa larga solo después de varias consultas nuevas (no después de las que salen de caché).
- [x] **R6.2** Si una página muestra captcha, solo ese dominio pasa a un ritmo más lento y aleatorio. Se usa la página guardada si existe y se sigue con lo demás, sin esperar indefinidamente.
- [x] **R6.3** Quitar Nicovita de `fuentes.INACTIVAS`. Correr Honduras, validar 3 productos y anotar el tiempo.
- [x] **R6.4** Correr Ecuador y México, y comparar con los CSV guardados el 2026-10-20 (no existen; se comparó con `data.zip`, 2026-10-29).

## R7 — México (territorio separado)

- [x] **R7.1** Correr México completo con el esquema nuevo y revisar `presentaciones_nuevas.csv`.
- [x] **R7.2** Revisar las 144 pistas de SENASICA y listar los competidores nuevos con datos útiles (Aquatec, El Pedregal, Oromar, Skilla, Winfish Zeigler).
- [-] **R7.3** El usuario decide cuáles de esos competidores se agregan (por registro oficial o por carga manual). Decisión 2026-11-09: por ahora ninguno; los candidatos quedan anotados en `revision_pendiente.md`.
- [x] **R7.4** Buscar más competidores con catálogo web público (fichas con tamaño, proteína o etapa) en los 5 países, además de los de SENASICA. Solo listar con evidencia en el README del país; implementar cada uno es una fase aparte (pedido del usuario 2026-11-09; research delegado a Codex).
- [x] **R7.5** El Pedregal (México): scraper de la tabla HTML de crustáceos (`el-pedregal.com/alimento/crustaceos`, todas las categorías) + PDF de extruidos si aporta. Validar 3 productos.
- [x] **R7.6** AQUATEC (México) vía nutrimentos.com.mx: scraper aceptando el certificado SSL inválido de ese dominio (decisión del usuario 2026-11-09). Sin heredar campos entre variantes. Validar 3 productos.
- [x] **R7.7** Prilabsa (Ecuador, distribuidor): catálogo PDF (Higashimaru, Mackay Marine; Zeigler solo si no está ya cubierto). Prioridad baja: Ecuador ya está mapeado.
- [x] **R7.8** Skilla (BioBlue/Grupo NU3, México): `bioblue.com/skilla/`. Tamaños en las imágenes de cada etapa (OCR), proteína vacía (no se publica). Validar 3 productos.
- [x] **R7.9** ProAqua (distribuidor, México): alimentos formulados de la categoría Camarón (Biogrow Formula 1–4, Biogrow XT Ultra, Epicore Epifeed MBF/LHF, Epibal). `empresa` = fabricante. Validar 3 productos.

## R8 — Centroamérica (Honduras, Nicaragua, Panamá)

Cada país sigue dos pasos: primero **descubrir** (solo buscar y anotar en el README del país, sin código), después **construir** (solo si apareció una fuente).

- [x] **R8.1** Honduras: buscar un registro público de alimentos para animales (SENASA).
- [-] **R8.2** Honduras: implementarlo como fuente complementaria (igual que SENASICA), si existe.
- [x] **R8.3** Nicaragua: buscar un registro público (IPSA).
- [-] **R8.4** Nicaragua: implementarlo, si existe.
- [x] **R8.5** Panamá: buscar un registro público (MIDA / APA).
- [-] **R8.6** Panamá: implementarlo, si existe.
- [x] **R8.7** Plantilla Excel de carga manual por país, con las mismas columnas, que `merge_human` importa. Puede hacerse en paralelo a R8.1–R8.6.
- [x] **R8.8** Buscar en los ministerios de agricultura (MIDA Panamá, SAG/SENASA Honduras, MAG/IPSA Nicaragua, SADER México) listados públicos de alimentos para camarón registrados. Pista: MIDA publica `Alimentos-nacionales-vigentes-2026-1.pdf`. Research delegado a Codex; resultado en `specs/features/R8.8-ministerios/hallazgos.md`. PDF de MIDA verificados (bajan con User-Agent de navegador).
- [x] **R8.9** MIDA Panamá: parser de los PDF nacional y PGA (`requests` con UA de navegador + `pdfplumber`) hacia `registros_oficiales`; filtrar camarón (explícitos + MATEMAX/AQUANASA por cruce curado) y vigencia por fecha. Validar 3 registros.
- [x] **R8.10** NasaFeed Aquanasa (Panamá): ficha PDF Línea Premium; el sitio no responde y se usa la copia de Wayback (decisión 2026-11-09). 3 filas por proteína, tamaño vacío.
- [x] **R8.11** Italcol AQUAMARÓN 35 como fuente de Panamá (decisión 2026-11-09): 1 fila.

## R9 — Corrida completa

- [x] **R9.1** `pipeline.py` completo: los 5 países, tiempo total, nulos por columna y presentaciones nuevas. Se entregan los Excel de `data/powerbi/`.

## R10 — Empaquetado

- [x] **R10.1** Tesseract dentro del `.exe` (decisión 2026-11-09): `src/ocr.py` + `ScraperCompetencia.spec`.

## R11 — Competencia de Ignis e InVita (hatchery)

Competidores directos de los suplementos LifeStart de Skretting: Ignis (copépodo *Calanus* pasteurizado) e InVita (líquido con microesferas de gel). Zeigler EZ (Ecuador y México) y Epicore Epifeed LHF (México) ya están. Se descubre primero y se construye solo si aparece una fuente (igual que R8).

- [x] **R11.1** Descubrir: para cada competidor y cada uno de los 5 países, dónde se vende y si hay una ficha que se pueda scrapear. Los competidores son Cargill LiquaLife; copépodos congelados (Reed ARPods, Megasupply); INVE (pasta de Artemia, dietas de hatchery); Epicore en Ecuador; hatchery en Honduras, Nicaragua y Panamá. El resultado va a `specs/features/R11.1-hatchery/hallazgos.md` y a los README de cada país, sin código.
- [x] **R11.2** Agrizon Ecuador (hatchery). Zeigler, Mackay y Bernaqua ya estaban (por Prilabsa y Agripac). Entran Megasupply Megalikuid B/C (líquido, rival de InVita) como fuente nueva `megasupply`, la fila Prilabsa Biomasa de Artemia Congelada y la proteína vacía de los Bernaqua de Agripac (decisión 2026-11-09).
- [x] **R11.3** ProAqua México: microalgas Reed Mariculture para camarón (Instant Algae Isochrysis 1800, Tetraselmis 3600, TW 1200, TP 1800 y LPB Frozen Shellfish Diet). Reabre R7.9. N-Rich queda fuera, porque es enriquecedor de rotífero (decisión 2026-11-09).
- [-] Cargill LiquaLife, INVE, Reed ARPods, Megasupply, Epicore Ecuador y Centroamérica: no tienen una fuente por país (ver hallazgos).

## Después (decidido 2026-11-09)

- [-] Entregable / reporte de Power BI para gerencia: lo hace el usuario.
- [x] Histórico vs snapshot: cada corrida **reemplaza** a la anterior (ya funcionaba así).
- [x] Tesseract dentro del `.exe` → R10.1.
- [x] Agripac Ecuador: 18/38 filas sin proteína quedan vacías; los vacíos se llenan a mano.

## R12 — Ecuador cerrado y ampliación de Centroamérica

- [x] **R12.1** [Cierre definitivo de Ecuador](features/R12.1-cierre-ecuador/): versionar los seis Excel verificados fuera de la salida regenerable y comprobar que publicar otro país no cambia ninguno.
- [x] **R12.2** [MateMAX en Panamá](features/R12.2-matemax-panama/): una fila de Farallon Aquaculture, extruido para reproductores, contrastada con la ficha de Sea Technology y MIDA RA-2550-25. Empaques sin crear tallas; regresión de AQUANASA y AQUACAMARON verificada.
- [x] **R12.3** [Surtido de Honduras](features/R12.3-surtido-honduras/): 0 de 12 variantes de Aquafauna con venta local verificable. Se cierra sin contactar a Bio Larva y sin publicar filas. No se obtuvo el catálogo local de Aquafeed; Skretting la identifica como planta propia. [Evidencia](../src/paises/honduras/README.md#r123--verificación-del-surtido-hondureño-2026-11-20).
- [x] **R12.4** [Trazabilidad en Power BI sólo fuera de Ecuador](features/R12.4-fuente-url-powerbi/): los cuatro países actualizables publican `fuente_url` por fila o vacío. Anexo por nombre validado sobre los Excel reales (857 filas); los seis libros del cierre de Ecuador conservan sus 16 columnas y sus huellas.

## R13 — Ampliar la cobertura comercial fuera de Ecuador

Una fase por fuente o investigación. Rastrear empresas y líneas omitidas de marcas conocidas; registrar país, fabricante, distribuidor, evidencia y pendientes. Un registro, una sucursal o un catálogo internacional por sí solos no acreditan el surtido local.

- [x] **R13.1** [Bernaqua México](features/R13.1-bernaqua-mexico/): nueve fichas de ADM/Malta Texo revisadas, ocho referencias acreditadas, 11 filas con URL y un conflicto PL 50/150 documentado. [Agrodata](https://agrodata.com.mx/products?animal=camaron) ofrece cuatro líneas de Vimifos: fuente de contraste, no fabricante nuevo.
- [x] **R13.2** [INVE en Honduras via Servigroup](features/R13.2-inve-honduras/): líneas Frippak Fresh, Frippak PL FEEDS, Frippak Raceway y BREED-S FRESH verificadas con Servigroup (Honduras, RTN 06019013599601); equipo (Magneta Sep-Art) y probióticos (Sanolife MIC/PRO-2/PRO-W) filtrados; contraste ≥3 productos vs reedmariculture.com y PDF académico. [README del país](../src/paises/honduras/README.md).
- [x] **R13.3** Dirigido a Nicaragua: anunciado Prilacentro S.A. (Zeigler, Managua) y Acuapesca (candidata sin evidencia local, Perú); Servigroup S.A. (RUC J0310000354588, listado bajo Nicaragua); Megasupply (Chinandega, FB); oferta local confirmada: Sahlman Seafoods of Nicaragua S.A. (Camarón Entero de Cultivo, Camarón Cola) y Camarones Nica (Managua). Candidatas sin evidencia local: INPESCA, CAMANICA, CEFAS. [Detalle](features/R13.3-nicaragua/validation.md).
- [x] **R13.4** [Panamá](features/R13.4-panama/): surtido Zeigler vía Prilabsa Panamá acreditado (oficina de Prilabsa en Panamark Free Zone + fichas DDG de productos Prilabsa Al022/Al007 + LinkedIn Zeigler); registro MIDA RA-2447-23 de Excelente Camarón de Avícola Grecia vigente hasta 2028-04-10; ficha/oferta comercial sin evidencia → candidato documentado.
- [-] **R13.5** [Cobertura de los cuatro mercados](features/R13.5-cubrimiento-mercados/validation.md): se detuvo en el límite de seis rondas, con 0/2 rondas sin novedades. Lo encontrado en México pasa a R16; Centroamérica queda como candidata documentada (decisión del usuario 2026-12-02).

## R14 — Ecuador: revisión prioritaria solicitada el 2026-12-01

- [x] **R14.1** [Carga comercial sin RSU](features/R14.1-ecuador-comercial/validation.md): 282 filas, 10 marcas, solo pasante y scraping. Siete fuentes revisadas; HAID pasa de 16 a 22 filas web. Reemplaza la carga de R12.1 en la misma carpeta de Power BI.

## R15 — Scraping comercial de Perú y Nicaragua

- [x] **R15.1 — Perú** [Nicovita Perú](features/R15.1-peru/validation.md): `peru` en el pipeline; catálogo `nicovita.com/?pais=peru` → 7 dietas, 31 filas con `fuente_url`. Captcha de Radware evadido con `r.jina.ai` (HTML) y Wayback (PDF). 4 productos contrastados.
- [x] **R15.2 — Nicaragua** [Prilabsa](features/R15.2-nicaragua/validation.md) (oficina en Chinandega; decisión del usuario 2026-12-02): fichas PDF de `www.prilabsa.com` → 17 dietas, 37 filas con `fuente_url` en Zeigler, Mackay Marine e Higashimaru. Nicovita `?pais=nicaragua` sigue en 0. 4 productos contrastados.

## R16 — México: empresas nuevas encontradas en R13.5

Cada fase: fixture real, un test por REQ y 3 o más productos contrastados con la fuente. `empresa` = fabricante.

- [x] **R16.0** Cierre de R13.5 como descartada y alta de R16 (decisión del usuario 2026-12-02). Sin código.
- [x] **R16.1 — Yorba** [validación](features/R16.1-yorba/validation.md) (Sinaloa/Nayarit): 14 filas (4 productos × % de proteína). [catálogo HTML](https://yorbaalimentosbalanceados.com/servicios-y-productos.html) → Migaja Estándar/Plus, Micropellet Estándar/Plus; los porcentajes son variantes. Diatosil queda fuera (producto para el estanque).
- [x] **R16.2 — Nutrimentos Acuícolas Azteca** [validación](features/R16.2-azteca/validation.md) (Jalisco): 3 filas. [página de la planta](https://aztecamexico.mx/planta-de-produccion/) → Iniciador (40 %, saco 25 kg), Crecimiento (35 %, saco 40 kg), Engorde Premium (saco 40 kg).
- [x] **R16.3 — Megasupply vía Acuaequipos** [validación](features/R16.3-megasupply/validation.md) (Cd. Obregón): 11 filas; `empresa` = «Megasupply», la grafía de Ecuador. [catálogo PDF 2024](https://acuaequipos.mx/catalogos/Catalogo_66eb401750328_18092024.pdf), pp. 18–24 → MegaSphe, MegaFlake, Mega Turem, MegaLikuid A/B/C. Acuaequipos solo en `fuente_url`.
- [x] **R16.4 — Kelproducts/AlgaMar** [validación](features/R16.4-algamar/validation.md) (Ensenada): 2 filas (`empresa` = AlgaMar), desde la ficha PDF vía `r.jina.ai` + `filesusr.com` + OCR; proteína vacía (rango). Algamaron (25–35 % de proteína), según el folleto de la [página acuícola](https://kelproducts-eng.com/aquacultural).
- [-] **R16.5 — ARY Agroindustrial** [validación](features/R16.5-ary/validation.md) (Sonora): sin fuente; las dos páginas de cultivo siguen en 404 y Wayback no tiene copia (2026-12-02). ARY queda como candidata, sin filas. Antes: las fichas devuelven 404; se busca copia en Wayback. Sin copia → `[-]` y ARY queda como candidata, sin filas.

## R17 — Reabrir las candidatas sin filas (decisión del usuario 2026-12-02)

Una fase por fuente. Mismas reglas que R16: fixture real, un test por REQ y 3 o más productos contrastados. Si no aparece una fuente → `[-]` con la evidencia.

- [x] **R17.1 — ARY Agroindustrial (México)** [validación](features/R17.1-ary/validation.md): 11 filas (6 semi intensivo + 5 intensivo) leyendo `/?pagename=<slug>`, porque el 404 venía del `.htaccess` roto; tamaño y presentación desde las 3 fichas cuyo nombre coincide con la pestaña. Antes: buscar las dos fichas de cultivo en otras copias (todas las capturas de Wayback con comodín, archive.today, `r.jina.ai`, redes sociales, PDF indexados).
- [x] **R17.2 — ARECA (Honduras)** [validación](features/R17.2-areca/validation.md): 12 filas (Camarón y Camarón SHT, de 25 a 40 %), con la Distribuidora ARECA Honduras (Choluteca) y una ficha de análisis por dieta (PNG + OCR). IM, Plus, Premium y Camarón Max no tienen ficha. Antes: distribuidora en Choluteca + [catálogo de camarón](https://www.areca.com.gt/camaron/) con fichas (CHT, SHT, IM, Plus, Premium, Camarón Max). Antes de escribir código, hay que decidir si alcanza como en R15.2 (oficina local + ficha).
- [-] **R17.3 — INVE vía Solacua (Panamá)** [validación](features/R17.3-inve-solacua/validation.md): sin fuente suficiente. Solacua Panama, S.A. solo tiene teléfono e importaciones, sin oficina ni bodega. No hay ficha local: la única con proteína es la de Reed Mariculture (EE. UU.), por variante. Decisión del usuario: `[-]`. Antes: [Breed-S, Epac, Frippak, Lansy](https://www.solacua.com/categoria-producto/productos/camaron/nutricion-camaron/alimentos-balanceados-camaron/). Hay que acreditar que la venta sea en Panamá.
- [-] **R17.4 — Cargill/ALCON (Honduras) y Purina (Nicaragua)** [validación](features/R17.4-cargill-alcon-purina/validation.md): sin fuente. Las páginas locales de Cargill (vía `r.jina.ai`) solo nombran las marcas, y las «Camaroninas» Purina aparecen únicamente en canales colombianos. No hay ninguna ficha. Antes: buscar una dieta con nombre en una fuente local.
- [x] **R17.5 — Hatchery de R11** [validación](features/R17.5-hatchery/validation.md): Epicore Ecuador (oficina en Guayaquil + fichas con registro ecuatoriano) → 12 filas (Epifeed AR1/LHF1/LHF2, Epicap O ×4, Epibal O ×4, Epi-Algae). LiquaLife, INVE y Reed ARPods, sin ficha local. En Centroamérica no hay nada que reutilizar de R17.2–R17.4. Antes: Cargill LiquaLife, INVE, Reed ARPods y Epicore (Ecuador). Buscar una ficha por país; en Centroamérica, reutilizar lo que salga en R17.2–R17.4.

## R18 — Skretting como referencia en Ecuador (decisión del usuario 2026-12-03)

- [x] **R18.1 — SKUs de Skretting del cuadro del pasante** [validación](features/R18.1-skretting-ecuador/validation.md): 29 filas de «Cuadro competidores Tabla» (columnas propias de Skretting, Elevia en micras). El cierre se republica: las 10 marcas previas no cambian de contenido (HAID solo cambia de orden) y entra Epicore (12, pendiente desde R17.5). Total 323 filas en 12 libros.
- [x] **R18.2 — Excel publicados con formato y validación de datos** [validación](features/R18.2-excel-validado/validation.md): 50 libros republicados sin cambiar datos; validación «Detener» en las 16 columnas (+ `fuente_url` libre). Pendiente: 20 `tipo_presentacion` fuera de la lista oficial.
- [x] **R18.3 — Filas propias de Skretting cargadas por el usuario, lista de presentaciones y Epicore** [validación](features/R18.3-skretting-manual/validation.md): `Skretting_manual.xlsx` como fuente (10 filas → 9 nuevas + 1 combinada; 3 `etapa_skt` recalculadas); 4 presentaciones a la lista oficial; Epicore se queda. Cierre: 332 filas en 12 libros.
