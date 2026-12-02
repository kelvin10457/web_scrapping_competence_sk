# R16.4 — Kelproducts/AlgaMar (México)

> Roadmap: [R16.4](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
Algas Marinas, S. A. (marca AlgaMar, sitio Kelproducts; Ensenada, B. C.) vende Algamaron®, alimento para camarón. La [página acuícola](https://kelproducts-eng.com/aquacultural) responde 403 con un desafío anti-bot a `requests`; se lee con `r.jina.ai` (README § Bloqueos). La ficha técnica en español (PDF de una página, solo imagen) se descarga desde el host de archivos de Wix (`26c86c.filesusr.com`), porque el dominio propio también da 403, y se lee con OCR. Hoy no hay filas de AlgaMar.

## Requisitos
- **REQ-1:** El scraper confirma que la página acuícola (vía `r.jina.ai`, HTML) enlaza la ficha `26c86c_1cbfe3cd164b456a8203937aa6429dd9.pdf`; si ya no la enlaza, falla con un error claro en vez de publicar datos viejos. Descarga el PDF desde `filesusr.com` y lo lee con `extract_pdf_text` (OCR).
- **REQ-2:** El parser exige que el texto sea la ficha de Algamaron para camarón y genera una fila por renglón de la tabla PRODUCTO (2 filas): «Algamaron Micropellet 30/35» y «Algamaron Pellet 30/35».
- **REQ-3:** Por fila: `tamano_pellet_mm` = primera dimensión de «2.00mm * 6.00mm» (2 y 2.4; diámetro × largo, criterio de Reed); `empaque_kg` = columna PRESENTACION (25, confirmada por «Sacos … de 25 kg»); `tipo_presentacion` = Extruido («pellet extruído (EP)»); `proteina_pct` vacío (la ficha da un rango 25–35 % y el «30/35» del nombre no está rotulado como proteína); etapas con `detectar_etapas` sobre el USO RECOMENDADO («de 3 a 8 gramos», «de 8 gramos a la cosecha») → vacías.
- **REQ-4:** `empresa` = «AlgaMar»; `fuente_url` = URL del PDF en `www.kelproducts-eng.com/_files/ugd/…` (el enlace que publica el sitio); `run()` registrado como `algamar`.

## Fuera de alcance
- NBK/AlgaBind (aglutinante), inhibidor de virus, Nutrikelp y ABKELP (abulón): no son alimento para camarón.
- Ficha en inglés (misma información).

## Restricciones de la constitución que más pesan acá
- Vacío antes que inferir (proteína en rango, etapa por gramos).
- Bloqueo: `r.jina.ai` y copia pública del archivo, sin Playwright ni servicios pagos.
