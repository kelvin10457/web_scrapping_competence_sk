# R15.2 — Nicaragua: fuente comercial con dietas ofrecidas en el país

> Roadmap: [R15.2](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
R13.3 dejó pistas comerciales (Prilacentro/Prilabsa con Zeigler, Servigroup, Megasupply) sin una fuente que nombre dietas ofrecidas en Nicaragua. Decisión del usuario 2026-12-01: el registro sanitario, una oficina local o un catálogo regional **por sí solos** no prueban oferta en el país.

## Requisitos
- **REQ-1:** Identificar una fuente comercial pública que nombre conjuntamente dietas para camarón y su oferta en Nicaragua (catálogo o página del país, oferta, lista de precios o compra con destino nicaragüense).
- **REQ-2:** Implementar su scraper en `paises/nicaragua/<empresa>.py` con fixture real y un test por requisito.
- **REQ-3:** `pipeline.py --pais nicaragua --empresa <e>` genera `data/powerbi/nicaragua/<Empresa>.xlsx` con `fuente_url`; ≥3 productos contrastados a mano.

## Fuera de alcance
- Copiar filas de Honduras u otros países a Nicaragua (decisión 2026-10-20).
- Registros IPSA: registrar no demuestra comercialización.

## Restricciones
- Vacío antes que inferir; sin Playwright/Selenium ni servicios pagos; evadir bloqueos sólo con cabeceras, huella TLS, proxy o copias públicas.
