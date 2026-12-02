# R15.2 — Validación (abierta)

**No se cumple REQ-1**, así que no hay scraper, filas ni Excel. La fase queda abierta.

## Fuentes comerciales probadas (2026-12-01)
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

## Qué falta para cerrarla
Una de estas tres cosas:
1. **Una fuente nueva:** que Nicovita publique productos en `?pais=nicaragua` (el motor de R15.1 los tomaría sin código nuevo: sólo `paises/nicaragua/nicovita.py`) o una página, lista de precios u oferta pública de Prilabsa/Megasupply/Servigroup para la sucursal nicaragüense.
2. **Una decisión del usuario:** aceptar "distribuidor con oficina y bodega en Chinandega + su catálogo con fichas" (Prilabsa) como evidencia suficiente. La API JSON de Prilabsa se puede scrapear sin bloqueo.
3. **Una copia guardada a mano:** abrir en el navegador los reportes del IAIP (por ejemplo `https://portalunico.iaip.gob.hn/ver_archivo/NjE1Njg5`), pasar la verificación y guardar el archivo en `data/manual/iaip/nicaragua/`. Esto sólo sirve si se acepta como evidencia una exportación de 2019.

## Resultado
Sin cambios de código ni datos. `pytest -q`: 405 pasan (corrida de cierre de R15.1).
