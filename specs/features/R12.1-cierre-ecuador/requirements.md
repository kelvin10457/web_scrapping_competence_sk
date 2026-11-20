# R12.1 — Cierre definitivo de Ecuador

> [Roadmap](../../roadmap.md#r12--ecuador-cerrado-y-ampliación-de-centroamérica)

## Contexto
El usuario dio por definitivos los seis Excel verificados del RSU, la web y el pasante. Un `--pais` limita la extracción, pero la publicación de Power BI vuelve a escribir y limpiar `data/powerbi/`. La copia existente en `data/cierres/ecuador/` es la que debe poder recuperar también quien clone el repo sin la carpeta local de auditoría.

## Requisitos
- **REQ-1:** El cierre contiene sólo Agripac (95 filas), BioMar (133), Cargill (99), HAID (88), Nicovita (104) y Skretting (147): 666 filas en la hoja `datos`, con el encabezado de Power BI, país `ecuador` y marca igual al archivo. Nombre y SHA-256 de cada libro coinciden con el manifiesto del cierre aprobado.
- **REQ-2:** Al publicar datos de Honduras o Panamá, incluso si se elimina un libro obsoleto de la salida regenerable, los nombres y bytes del cierre permanecen idénticos. La guía explica cómo excluir la salida regenerable de Ecuador al anexar el cierre.

## Fuera de alcance
Nuevos scrapers, otra auditoría del RSU, generación de un `.pbix` y cambios al esquema. Los hallazgos sobre Panamá y Honduras se conservan como fuentes para las siguientes fases, no como SKU ya publicados.
