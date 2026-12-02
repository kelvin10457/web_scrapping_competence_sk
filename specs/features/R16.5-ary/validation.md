# R16.5 — Validación

## Búsqueda de la fuente (2026-12-02)
| Intento | Resultado |
|---|---|
| `https://aryagroindustrial.com/` | 200; enlaza `/cultivo-intensivo` y `/cultivo-semi-intensivo`; ningún PDF ni ficha |
| `/cultivo-intensivo/` y `/cultivo-semi-intensivo/` (requests, Chrome UA) | 404 «Not Found» de Apache |
| Las mismas vía `r.jina.ai` | «Target URL returned error 404» |
| Wayback `wayback/available` (con y sin `/`) | sin capturas |
| Wayback CDX `aryagroindustrial.com/*` y `www.` | solo portada (301), robots, fuentes, `xmlrpc.php` y el video de 2023; ninguna página de cultivo ni ficha |

## Resultado
No hay fuente usable: **R16.5 queda `[-]`**. ARY sigue como candidata documentada (fabricante nuevo en Sonora), sin módulo y sin filas. Se puede reabrir si el sitio publica de nuevo sus fichas.
