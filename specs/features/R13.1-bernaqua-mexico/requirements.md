# R13.1 — Bernaqua en México

> Roadmap: [R13](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
ADM/Malta Texo lista Bernaqua en una categoría mexicana distinta de ApiCamarón. El listado anuncia disponibilidad en México, pero no acredita por sí solo el uso de cada referencia en camarón.

## Requisitos
- **REQ-1:** Descubrir desde las tarjetas de la categoría mexicana de Bernaqua todas las fichas, sin duplicados ni enlaces de navegación.
- **REQ-2:** Incluir sólo productos cuya ficha (incluida la etiqueta mexicana fotografiada) identifique al camarón como destinatario del alimento; no usar navegación, fichas relacionadas ni descripciones copiadas. Artemia Cysts enlaza y describe BioSpheres; excluir. La etiqueta de MeM Nature dice «supplementary feed for shrimp larvae and post-larvae»; usar su transcripción sólo mientras coincida la imagen verificada.
- **REQ-3:** Generar registros con nombre comercial completo (marca Bernaqua + línea), trazables a la ficha y fecha, con etapas, proteína, tecnología, empaque y tamaño sólo cuando estén publicados y sean atribuibles. Una fila por calibre explícito con unidad, o una por producto en su ausencia; normalizar en origen. El nombre genérico «Royal Seafood» de eaduana sin país ni fabricante no identifica el calibre del producto de ADM México.
- **REQ-4:** Exponer la fuente aislada `mexico/bernaqua` por el registro normal del pipeline; los resultados sólo corresponden a México y no duplican ApiCamarón.
- **REQ-5:** Leer los PDF mexicanos enlazados de BioSpheres y Royal Oyster. En BioSpheres prevalece la sección «Tamaños disponibles» por calibre (PL 150 frente a PL 50 en el encabezado); registrar la discrepancia. Separar los empaques por variante sin multiplicar filas. No confundir dosis o identificadores PL con tamaños.

## Fuera de alcance
- Ecuador, otros distribuidores, fuentes genéricas de otros países, contactos comerciales y las fases posteriores de R13.

## Restricciones de la constitución que más pesan acá
Vacío antes que inferir; conflicto → `schema.resolver_campo`; fixtures reales sin red en tests; al menos tres contrastes contra ficha y salida antes de cerrar.
