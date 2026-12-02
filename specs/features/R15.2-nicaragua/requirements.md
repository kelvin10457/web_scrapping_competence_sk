# R15.2 — Nicaragua: Prilabsa (oficina en Chinandega) con sus fichas técnicas

> Roadmap: [R15.2](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
R13.3 dejó pistas comerciales (Prilacentro/Prilabsa con Zeigler, Servigroup, Megasupply) sin una fuente que nombre dietas ofrecidas en Nicaragua. La decisión del 2026-12-01 (un registro, una oficina local o un catálogo regional **por sí solos** no prueban oferta) se ajusta el **2026-12-02**: el usuario acepta Prilabsa, que tiene oficina y bodega en Chinandega, como evidencia de oferta en Nicaragua **si la dieta tiene ficha técnica PDF**. La API (`productos.prilabsa.com/wp-json/wp/v2/productos`) no trae el PDF (campo vacío en los 105 productos), así que se scrapea `www.prilabsa.com`.

`www.prilabsa.com` es una SPA: la portada carga `assets/index-*.js`, que carga en diferido `assets/cotizacion-*.js`. Ese chunk trae el inventario (`{id:"AL001",…,category:"alimentos",…,assets:{pdf:{downloadUrl:"/assets/pdfs/productos/AL001_ADVANCE_FEED.pdf",exists:!0}}}`). Cada ficha es un PDF de una página con el mismo formato que las páginas del catálogo regional que ya parsea Ecuador (R7.7).

## Requisitos
- **REQ-1:** Descubrir las fichas de alimentos sin URL fija: portada → `index-*.js` → `cotizacion-*.js` → registros con `category:"alimentos"` y PDF con `exists:!0`. Se guardan el código, el nombre, la descripción y la URL absoluta del PDF.
- **REQ-2:** `empresa` = fabricante (Zeigler, Mackay Marine, Higashimaru), como en Ecuador (decisión 2026-11-09). Se toma de las fuentes públicas de Prilabsa, en este orden: (a) el texto de la ficha PDF; (b) la descripción del producto en el inventario del sitio; (c) el índice del catálogo regional de Prilabsa, cuando el título de la ficha o el nombre del sitio coinciden **exactamente** (sin el paréntesis y sin signos) con el primer renglón de una página del catálogo, o con los dos primeros juntos ("SHRIMP MEAL" + "STARTER 55-15"). No se infiere por prefijo: EZ Larva Ultra no es EZ Larva. Sin fabricante, el producto queda fuera y se avisa. Así quedan fuera también los congelados sin marca (artemia adulta, calamares, krill, mejillones).
- **REQ-3:** Los campos se extraen de la ficha con las reglas de R7.7 (un renglón por tamaño publicado, proteína sólo con un valor único, empaque = pesos de envase, etapas con `schema.detectar_etapas`). `pais` = `nicaragua` y `fuente_url` = URL del PDF. Una ficha sin texto o que sólo dice "Documento en proceso de actualización" (MPs, 2026-12-02) no da filas y se avisa. Una ficha que no se puede bajar se avisa y no corta la corrida.
- **REQ-4:** `paises/nicaragua/prilabsa.py` en `fuentes`, en el `.spec` de PyInstaller y en el pipeline: `pipeline.py --pais nicaragua --empresa prilabsa` genera `data/powerbi/nicaragua/<Empresa>.xlsx` con `fuente_url`. Al menos tres productos contrastados a mano con su PDF.

## Fuera de alcance
- Copiar filas de Honduras u otros países a Nicaragua (decisión 2026-10-20).
- Registros IPSA: registrar no demuestra comercialización.
- Skretting.

## Restricciones
- Vacío antes que inferir; sin Playwright/Selenium ni servicios pagos; evadir bloqueos sólo con cabeceras, huella TLS, proxy o copias públicas.
