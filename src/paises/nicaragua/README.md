# Nicaragua

**Fuente automatizada (R15.2, 2026-12-02): Prilabsa**, distribuidor con oficina y bodega en Chinandega. Decisión del usuario: basta como evidencia de oferta si la dieta tiene ficha técnica PDF.

| Módulo | Qué hace |
|---|---|
| `prilabsa_scraper.py` | Portada de `www.prilabsa.com` (SPA) → `assets/index-*.js` → `assets/cotizacion-*.js` → inventario de la categoría alimentos con su PDF; baja las fichas a `data/raw/prilabsa_ni/` (30 días) |
| `prilabsa_parser.py` | Ficha suelta → filas, una por tamaño publicado (formatos propios de las fichas; reusa los helpers de `paises/ecuador/prilabsa_parser.py`) |
| `prilabsa.py` | `empresa` = fabricante: ficha PDF → descripción del sitio → índice del catálogo regional (coincidencia exacta del nombre). Sin fabricante o con ficha en actualización, se avisa y queda fuera |

Comando: `pipeline.py --pais nicaragua --empresa prilabsa` → `data/powerbi/nicaragua/{Zeigler,Mackay Marine,Higashimaru}.xlsx`. La API `productos.prilabsa.com/wp-json/wp/v2/productos` no sirve: no trae el PDF.

Nicovita no publica productos para Nicaragua (`?pais=nicaragua` = 0, verificado 2026-12-02). Los productos de otras empresas se cargan a mano en `data/competencia_human.xlsx` (campo `pais` = `nicaragua`). **No se duplican filas de otros países.**


## Descubrimiento R8.3 (2026-11-09)

Buscado: registro público de alimentos para animales (IPSA) y catálogos de competidores de camarón.

| Fuente | URL | Qué trae | Formato | Login / captcha | Utilidad |
|---|---|---|---|---|---|
| Presentación IPSA sobre regulación de alimentos para animales | https://ipsa.gob.ni/Portals/0/Noticias/Congreso%20bovino/REGULACION%20DE%20ALIMENTOS%20PARA%20ANIMALES.pdf | Marco de registro sanitario de IPSA. **No es un listado de productos.** | PDF | No | Baja |
| Procedimiento de registro sanitario de productos de alimentación animal (2013) | https://nicaragua.justia.com/nacionales/resoluciones/procedimiento-para-el-reconocimiento-de-registro-sanitario-de-productos-utilizados-en-alimentacion-animal-sep-17-2013/gdoc | Requisitos y renovación (3 meses antes del vencimiento) | Web | No | Baja |
| Nicovita camarón (ficha técnica Finalis) | https://nicovita.com/wp-content/uploads/2020/07/FT-NICOVITA-FINALIS-CAMARON.pdf | Producto de la marca, sin distribución específica en Nicaragua | PDF | No | Media (ya cubierta por Nicovita Honduras, no duplicar) |
| Cargill (Purina) en Nicaragua | https://panoramaacuicola.com/2017/11/29/cargill-invierte-en-planta-procesadora-de-alimentos-para-camarones/ | Planta de alimento para camarón (noticia de 2017) | Web | No | Baja, dato antiguo |

**Resultado:** IPSA no publica un listado de piensos registrados que se pueda consultar. **Nada que implementar en R8.4.** Se carga a mano (R8.7).

## Competidores nuevos R7.4 (2026-11-09)

Sin fuente técnica nueva (research con Codex).

## Hatchery / competencia de Ignis e InVita, R11.1 (2026-11-09)

No apareció ningún distribuidor de alimentos de hatchery con ficha pública. Detalle en `specs/features/R11.1-hatchery/hallazgos.md`.

## R13.3 — investigación, Nicaragua (2026-11-20)

Búsquedas realizadas (DDG html + r.jina.ai + webfetch):

| Candidato | Evidencia | Dato |
|---|---|---|
| Prilacentro S.A. (anunciado) | https://w.zeiglerfeed.com/where-to-buy/ — HTML “Nicaragua: Prilacentro S.A. +505-2341-7152 informacion@prilabsa.com.hn” | Managua; Zeigler Licensee; distribuye Zeigler |
| Acuapesca (candidata sin evidencia local) | DDG “Aquapesca shrimp feed Nicaragua” → https://acuapesca.com/ (Perú; productos Tallo Coral/Tallo Solo; RUC 20136740351) | sin oferta local identificada en Nicaragua |
| Servigroup S.A. (registro) | https://servigroups.com/sobre-nosotros — “Nicaragua: Servigroup S.A RUC: J0310000354588” | entidad publicada bajo Nicaragua; catálogo compartido (INVE, etc.) — no prueba surtido local |
| Megasupply (presencia local) | https://www.linkedin.com/company/megasupplyusa (Honduras, Nicaragua & Panama; “Chinandega, Kissinger”); https://www.megasupply.com/about-us/; https://www.facebook.com/MegasupplyNic | Roth (feed, probióticos, equipos); línea local |
| Sahlman Seafoods of Nicaragua S.A. (oferta verificada) | https://sahlmanseafood.com.ni/productos.php (Camarón Entero de Cultivo 1kg/2kg/4lb; Camarón Cola Shell-on 2kg/4lb/5lb; marca BeeGee); /contacto.php (km. 138 Carretera Chinandega El Viejo); https://www.yelu.com.ni/company/8560/SAHLMAN_SEAFOODS_OF_NICARAGUA_SA | empresa local |
| Camarones Nica Managua | https://www.facebook.com/camaronesnica505 | FB público |
| INPESCA (candidata, sitio bloqueado) | DDG jina “Aquapesca shrimp feed Nicaragua” → INPESCA, govserv, facebook/inpescaNic — “PLANTAS PROCESADORAS PURÍSIMAS” | institución pública |
| CAMANICA — Camarones de Nicaragua S.A. (candidata, sitio bloqueado) | https://interfishmarket.com/en/company.aspx?id=108553 | marketplace |
| CEFAS — caf.com.ni/venta-local (candidata, bloqueado) | DDG jina “feed para camarón Managua Nicaragua” → caf.com.ni/venta-local | Managua |

Vacío antes que inferir: los candidatos sin evidencia local quedan sin oferta publicada. Detalle: `specs/features/R13.3-nicaragua/validation.md`.

## Cobertura R13.5

No hay libro de Power BI para Nicaragua. Prilacentro, Servigroup y Megasupply son pistas de distribución; las fuentes citadas no identifican una dieta de venta local por nombre. El camarón entero o en cola de Sahlman es marisco para consumo, no pienso. La mención de Camarones Nica tampoco acredita alimento. [Evidencia de IPSA, canales y pendientes](../../../specs/features/R13.5-cubrimiento-mercados/validation.md).
