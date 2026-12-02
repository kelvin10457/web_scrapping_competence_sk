# R15.1 — Perú: Nicovita (catálogo peruano)

> Roadmap: [R15.1](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
Perú no existe como país en el pipeline. Nicovita (Vitapro, Lima) publica un catálogo propio para Perú en `https://nicovita.com/categoria/camarones/?pais=peru`: 11 enlaces `/productos/nicovita-*-peru*/` que, sin alias, son 7 dietas con ficha PDF. El motor compartido `_compartido/nicovita` ya acepta el sufijo `-peru`. Hoy nicovita.com responde con el captcha de Radware a `requests` y también a `curl_cffi` después de unas pocas consultas; las fichas PDF (`/wp-content/uploads/`) responden directo, pero tras dos captchas `netutil` deja de consultar el dominio en la corrida. El lector público `r.jina.ai` (gratuito, sin clave) devuelve el HTML renderizado de las páginas, con los mismos enlaces a las fichas.

## Requisitos
- **REQ-1:** `peru` es un país del esquema (`schema.PAIS_VALUES`), con paquete `paises.peru` cuyo `FUENTES` es `['nicovita']`. Su Excel de Power BI lleva `fuente_url` (17 columnas), como Honduras, México, Nicaragua y Panamá.
- **REQ-2:** Del listado real de Perú se descubren los 11 enlaces. Cuando dos páginas son alias (mismo título y misma ficha PDF), queda la que no repite el país dentro del slug: `nicovita-katal-peru/` antes que `nicovita-katal-peru-engorde-peru/` (misma página "Nicovita Katal Perú" bajo la categoría Engorde). Si sólo quedara esa URL, su slug es `katal-engorde`, sin el país intermedio.
- **REQ-3:** Cuando nicovita.com responde con captcha, la página se pide a `https://r.jina.ai/<url>` con `X-Return-Format: html`. Sólo se acepta si su `<title>` termina en `» Nicovita` (el captcha se titula "Radware Captcha Page"; las páginas reales también cargan el script de Radware); entonces se guarda en la misma caché HTML. Si el lector falla o no trae la página, se mantiene el comportamiento anterior (copia guardada o `BlockedError`). Una ficha PDF bloqueada (tras dos captchas `netutil` deja de consultar nicovita.com en la corrida) se toma de su copia más reciente en Wayback (`/web/<fecha>id_/<url>`), sólo si empieza con `%PDF`; si no, sigue el `BlockedError`.
- **REQ-4:** `fuentes.run_fuente("peru", "nicovita")` sobre las páginas reales genera las 7 dietas: Nicovita Classic, Classic AD, Katal, Katal AD, Origin, Origin Precria y Térap, una fila por par (proteína, tamaño) de su ficha, con `pais = peru` y `fuente_url` de la página peruana. Térap se marca como producto de salud.
- **REQ-5:** `pipeline.py --pais peru --empresa nicovita` genera `data/processed/peru/nicovita.csv` y `data/powerbi/peru/Nicovita.xlsx` con `fuente_url` en todas las filas. ≥3 productos contrastados a mano con la página y la ficha (nombre, proteína y tamaño).

## Fuera de alcance
- Otras empresas en Perú (sin catálogo peruano publicado encontrado en esta fase; Skretting es la empresa del usuario).
- Cambiar el orden o los nombres ya publicados de Ecuador, Honduras y México.
- Registros oficiales peruanos (SENASA): registrar no demuestra comercialización.

## Restricciones de la constitución que más pesan acá
- Vacío antes que inferir: el nombre sale del slug curado, los atributos de la ficha PDF.
- Evadir bloqueos con copias públicas o proxy está permitido (decisión 2026-11-09); sin Playwright/Selenium ni servicios pagos.
- Normalizar en el parser (motor compartido existente).
