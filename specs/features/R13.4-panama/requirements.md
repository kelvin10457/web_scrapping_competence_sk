# R13.4 — Panamá

> Roadmap: [R13.4](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
Verificación del surtido panameño vía fuentes públicas (investigación: sin scraping, sin publicación de filas). Hostilidad mínima: Prilabsa sella via DDG html y productos DDG.

## Requisitos
- **REQ-1:** When se verifica el surtido de Zeigler en Panamá, then se acredita vía Prilabsa Panamá: presencia de la oficina de Prilabsa en Panamark Free Zone (Vía Panamericana, Corregimiento Pacora, Galeras 11 y 12, +507 636 01820) en el catálogo Octubre de Prilabsa, y productos de Zeigler listados por Prilabsa (LARVA Z - PLUS, LARVA AP 100, EZ LARVA, SHRIMP MEAL STARTER 55-15, PRE-MIX SHRUM... PL).
- **REQ-2:** When se busca Excelente Camarón (Avícola Grecia), then se registra el producto con datos vigentes: MIDA RA-2447-23 — EXCELLENT CAMARÓN, AVÍCOLA GRECIA, S.A., vigencia 2028-04-10, verificado contra el PDF vivo del MIDA (idéntico al fixture de R8.9).
- **REQ-3:** When se busca ficha/oferta de Excelente Camarón, then no se encuentra oferta comercial pública (catálogos de Prilabsa, PGA de MIDA): candidata documentada sin evidencia de oferta; sin filas publicadas.

## Fuera de alcance
- Sin scrapeo ni publicación de datos nuevos en Power BI.
- Sin contacto a proveedores (solo fuentes públicas).
- Ecuador y otros países: fuera de esta fase.

## Restricciones de la constitución que más pesan acá
- Vacío antes que inventar (`mission.md`).
- Fixtures reales: PDFs vivo parseados con `registros_oficiales.parse_mida_nacional/parse_mida_pga`; sin red al correr pytest.
