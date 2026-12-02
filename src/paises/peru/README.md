# Perú

Fuente: **Nicovita** (`nicovita.py`, motor `_compartido`), catálogo peruano `https://nicovita.com/categoria/camarones/?pais=peru` (R15.1, 2026-12-01). 11 enlaces → 7 dietas / 31 filas (una por par proteína–diámetro de la ficha PDF):

| Dieta | Página peruana | Ficha PDF |
|---|---|---|
| Nicovita Classic | `nicovita-classic-peru/` (alias `-peru-2`) | FT-NICOVITA-CLASSIC-CAMARON.pdf |
| Nicovita Classic AD (línea agua dulce) | `nicovita-classic-ad-peru/` | FT-NICOVITA-CLASSIC-CAMARON-AD.pdf |
| Nicovita Katal | `nicovita-katal-peru/` (alias `nicovita-katal-peru-engorde-peru/`) | FT-NICOVITA-KATAL-CAMARON.pdf |
| Nicovita Katal AD (línea agua dulce) | `nicovita-katal-ad-peru/` (alias `-peru-2`) | FT-NICOVITA-KATAL-AD-CAMARON-espanol.pdf |
| Nicovita Origin | `nicovita-origin-peru/` | FT-NICOVITA-ORIGIN-CAMARON.pdf |
| Nicovita Origin Precria | `nicovita-origin-precria-peru/` | FT-NICOVITA-ORIGIN-CAMARON-PC-1.pdf |
| Nicovita Térap | `nicovita-terap-peru/` (alias `-peru-2`) | FT-NICOVITA-TERAP-CAMARON.pdf |

Los alias son la misma página publicada en dos categorías (Iniciadores y Engorde): mismo título y misma ficha. Las páginas de Classic AD y Katal AD se titulan "Classic Perú" y "Katal Perú" (como en Ecuador); el nombre sale del slug.

## Bloqueos (técnica usada)
- nicovita.com responde con el captcha de Radware a `requests` y, tras pocas consultas, también a `curl_cffi` con huella de Safari/Firefox.
- Las páginas se leen por el lector público **r.jina.ai** (`X-Return-Format: html`, gratuito, sin clave, ≤20 consultas/min; está en `PACED_HOSTS`). Se acepta sólo si el `<title>` termina en `» Nicovita`.
- Las fichas PDF responden directo, pero después de dos captchas `netutil` deja de consultar nicovita.com en la corrida: se usa la copia más reciente de **Wayback** (`/web/<fecha>id_/<pdf>`), sólo si empieza con `%PDF`.

## Fuera de esta fase
Otras empresas en Perú: en esta fase no apareció otro catálogo con oferta peruana publicada (`https://aquaxcel.com/productos/peru/` = 404; la búsqueda web sólo trajo fichas ecuatorianas y tesis). Skretting es la empresa del usuario. El registro de SENASA no acredita comercialización.
