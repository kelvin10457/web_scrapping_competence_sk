# R12.4 — Plan

1. Probar ambos contratos con los libros del cierre, los CSV reales y una carga manual con y sin enlace. Cubrir la ruta de Nicaragua aunque todavía no publique filas.
2. En `src/powerbi.py`, conservar la URL junto con la fila y seleccionar el esquema al escribir cada grupo país/empresa.
3. Regenerar sólo los Excel actualizables desde el master vigente. Comparar las 16 columnas comunes con los archivos anteriores y los enlaces con sus filas de origen.
4. Documentar el anexo de dos consultas con `Table.Combine` en `docs/powerbi.md`; verificar con los archivos publicados, el manifiesto y la suite completa.
