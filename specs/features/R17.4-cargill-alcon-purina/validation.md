# R17.4 — Validación

## Búsqueda de la fuente (2026-12-02)
| Intento | Resultado |
|---|---|
| `cargill.com.hn`, `cargill.com.ni`, `cargill.com/worldwide/nicaragua-es` (requests) | 403 |
| Las mismas vía `r.jina.ai` | Honduras: «ALCON… nutrición animal», con la lista de especies y sin ninguna dieta. Nicaragua: la marca Purina y sus alimentos para mascotas, sin ninguna dieta de camarón |
| Búsqueda web ALCON camarón Honduras | Cargill compró ALCON en 1969 y opera en 11 ciudades, entre ellas Choluteca. ALCON nombra el camarón como especie, sin dietas, fichas ni proteína |
| Búsqueda web Purina Camaronina Nicaragua | Las «Camaroninas» 25/30/35/40 solo aparecen en distribuidores con canal +57 (Colombia), [Agro La Hacienda](http://www.agrolahacienda.com/?page_id=18) entre ellos |
| [Panorama Acuícola, 2017](https://panoramaacuicola.com/2017/11/29/cargill-invierte-en-planta-procesadora-de-alimentos-para-camarones/) | Nueva planta de alimento para camarón en Nicaragua; no nombra dietas |
| [SICA, sistema de nutrición de Cargill](https://www.sica.int/busqueda/Noticias.aspx?IDItem=46049&IDCat=2&IdEnt=47) | 403 directo; `r.jina.ai` → desafío Cloudflare |
| `elproductor.com` (planta 2018) | 429 |
| R13.5 (contexto) | En 2023 se cancelaron registros de alimento de camarón de Cargill en Nicaragua, y en 2024 los productores compran en Honduras |

## Resultado
Ninguna fuente local nombra una dieta de camarón de ALCON o de Purina, y no hay ficha técnica por producto. **R17.4 queda `[-]`.** Cargill sigue representada en Ecuador y México. En Honduras y Nicaragua se mantiene como candidata, sin filas.
