# R13.4 — Validación (Panamá)

## Requisito → evidencia
| REQ | Evidencia | Estado |
|---|---|---|
| REQ-1 | Catálogo Octubre de Prilabsa (fixture: `tests/fixtures/panama/CATALOGO_PRODUCTOS_OCTUBRE_PRILABSA_2025.pdf`, publicado el 13 ene 2026): bloque PANAMÁ — CIUDAD DE PANAMÁ, Panapark Free Zone, PACORA, Galera 11 y 12, +507 636 01820 — y productos de Zeigler (LARVA Z - PLUS, LARVA AP 100, EZ LARVA, SHRUM... SHRIMP MEAL, STARTER 55-15, PRE-MIX SHRUM PL). Fichas DDG de `productos.prilabsa.com` (Al022, Al007). Prilabsa = distribuidor exclusivo de Zeigler (anuncio Zeigler); LinkedIn Zeigler (nov 2026): "Zeigler's Diego Flores recently had the opportunity to visit key hatcheries across Panama, alongside our valued distributor". | Verificado (surtido acreditado via Prilabsa Panamá: oficina + ofertas públicas + fichas DDG) |
| REQ-2 | PDF vivo de MIDA (fixture: `tests/fixtures/panama/Alimentos-nacionales-vigentes-2026-1_live.pdf`, actualizado el 6 ene 2026 — idéntico al PDF de R8.9): RA-2447-23 — EXCELLENT CAMARÓN, clasificación ALIMENTO BALANCEADO, empresa_registro AVÍCOLA GRECIA, S.A., vigencia 2028-04-10. PDF vivo del PGA (`tests/fixtures/panama/Alimentos-registrados-en-PGA_v2026-01.pdf`, idéntico al fixture R8.9). | Verificado |
| REQ-3 | Búsquedas DDG html + fetch: "excelente camarón avícola grecia oferta panamá", "excelente camarón ficha oferta", "Avícola Grecia gathanasiadisr.com/avicola-grecia" → 0 resultados relevantes; catálogos de Prilabsa (fixtures JULIO y OCTUBRE) y PGA vivo: sin mención de EXCELLENT CAMARÓN. | Documentado (sin evidencia de oferta) |

## Cobertura documentada (investigación — cerrada por cobertura, no por cantidad de filas)
Búsquedas realizadas (DDG html, webfetch y curl, 2026-11-20):
1. "prilabsa panama" / "prilabsa panamark pacora galeras 11 y 12" / "prilabsa oficina panama": Prilabsa Panama, S.A. (Dunsguide: activa, ID fiscal, fundada el 1 ene 2017); oficina legacy.prilabsa.com/agencias (Panapark Free Zone, Vía Panamericana, Corregimiento Pacora, Galeras 11 y 12); Instagram ("Visítanos en #Panamá en Panamark Free Zone..."); LinkedIn Prilabsa.
2. "Zeigler feed Panamá Prilabsa" / "Avícola Grecia Excellent Camarón" / "EXCELLENT CAMARÓN Avícola Grecia Panamá": fichas DDG de `productos.prilabsa.com` (Al022 — "Dieta premium desarrollada por Zeigler Bros. Inc. (EE. U.S.), formulada específicamente para la alimentación de camarones desde la fase Zoea (Z) hasta Postlarval (PL)..."; Al007 — "Dieta líquida microencapsulada formulada por Zeigler Bros. Inc. (EE. U.S.)..."); catálogos de Prilabsa (Julio y Octubre) descargados a `tests/fixtures/panama/`.
3. "Avícola Grecia Panamá" / "Grupo Athanasiadis Ramos": DDG — gathanasiadisr.com (avicola-grecia/ no responde: HTTP 500), PANAMA Emprende (RUC 8837 98-91084 DV 75, ubicación Veraguas Santiago, Oper. 10/01/84), EMIS ("sede principal en Santiago. Opera en Poultry Hatcheries sector. Fundada en 1982"), cybo, nexdu, paginasamarillas, RG, DGPE.
4. "excelente camarón ficha oferta" / "excelente camarón feed" → 0 resultados relevantes.
5. MIDA: mida.gob.pa/documentos/alimentos-registrados/ (Alimentos registrados en PGA — publicado 13 ene 2026; Alimentos nacionales registrados actualizados al 2026 — Última modificación 6 ene 2026); PDFs bajados LIVE con UA de navegador a `tests/fixtures/panama/` (el PDF del PGA se re-publicó en la ruta `wp-content/uploads/2026/01/Alimentos-registrados-en-PGA.pdf`; la ruta vieja `wp-content/uploads/2023/08/...` ahora devuelve HTML 404).

## Validación contra la fuente real (≥3 productos)
| Producto | Campo | Fuente dice | CSV/Excel dice |
|---|---|---|---|
| Zeigler (via Prilabsa) | Producto de Prilabsa | DDG productos.prilabsa.com al022: "Dieta premium desarrollada por Zeigler Bros. Inc. (EE. U.S.), formulada específicamente para la alimentación de camarones desde la fase Zoea (Z) hasta Postlarval (PL). Diseñada para promover un rápido crecimiento..."; catálogo Octubre de Prilabsa: LARVA Z - PLUS, LARVA AP 100, EZ LARVA, SHRUM... SHRIMP MEAL STARTER 55-15, "30 a 45 días de cultivo, ZEIGLER crea el PRE-MIX SHRUM PL" | n/a (investigación; sin filas) |
| Avícola Grecia | Registro MIDA | MIDA vivo: RA-2447-23 — EXCELLENT CAMARÓN, AVÍCOLA GRECIA, S.A., vigencia 2028-04-10 | Coincide: mismo PDF que el fixture de R8.9 (mismos md5: 9189957d... == fixture) |
| AQUANASA 25/30/35, MATEMAX | Nombre del producto | PDF vivo de MIDA nacional (parse_mida_nacional) == fixture R8.9 | Coinciden |

## Candidatas sin evidencia de oferta (no publicadas)
| Candidato | Dato | Nota |
|---|---|---|
| Excelente Camarón (Avícola Grecia) | Ficha/oferta comercial | No se encontró oferta pública: 0 menciones en catálogos de Prilabsa, 0 en el PGA vivo, sitio de Avícola Grecia no responde (HTTP 500). Registro oficial: RA-2447-23 (REQ-2). Sin filas |
| Fichas de productos Prilabsa (Al022/Al007) | Fichas detalladas | Descargadas de productos.prilabsa.com (páginas JS; texto extraído por DDG html). |

## Conteo
Sin filas publicadas (investigación). CSV/Excel modificados: 0.

## Resultado
`pytest -q`: 393 pasan · commit: f17549d2fb2fc0565d60b5f5f61206167669aceb
