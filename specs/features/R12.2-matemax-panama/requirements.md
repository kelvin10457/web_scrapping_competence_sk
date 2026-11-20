# R12.2 — MateMAX en Panamá

> Roadmap: [R12.2](../../roadmap.md)

## Contexto
Panamá tiene cuatro filas comerciales. El registro PGA de MIDA identifica al titular de MateMAX; la ficha local de Sea Technology permite incorporar el alimento.

## Requisitos
- **REQ-1:** La ficha identificada como MateMAX genera una sola fila, de Farallon Aquaculture (cruce curado con RA-2550-25), con URL comercial interna. Una página sin ese producto no genera filas.
- **REQ-2:** De la descripción de la dieta semihúmeda se extraen `Extruido` y únicamente la etapa `reproductores`. No hay porcentaje de proteína ni calibre: proteína, tamaño y extremos vacíos.
- **REQ-3:** Los pesos de cajas y baldes se conservan en el CSV interno como `empaque_kg` múltiple (`1,2,10`); nunca se separan en SKU.
- **REQ-4:** `panama/farallon` funciona por el registro de fuentes y se incluye en el ejecutable. El Excel de Panamá incorpora un solo producto nuevo con el contrato actual. Contrastar también AQUANASA y AQUACAMARON con sus fichas.

## Fuera de alcance
Honduras, cambios de esquema de Power BI y cambios al cierre de Ecuador. El registro oficial sigue siendo complementario.
