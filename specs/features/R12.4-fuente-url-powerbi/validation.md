# R12.4 — Validación (2026-11-20)

| Requisito | Comprobación | Resultado |
|---|---|---|
| REQ-1 | `test_powerbi.py::test_fuente_url_por_fila_incluida_carga_manual` y contrato de los Excel publicados | La prueba falló primero por falta de la columna 17. Conserva las distintas fichas de Vimifos y deja vacías tanto la celda sin dato como la referencia «revision manual». Nicaragua se probó en una salida temporal. |
| REQ-2 | `test_cierre_ecuador.py` y `sha256sum -c` con el manifiesto R12.1 | Los seis originales conservan su SHA-256, sus 16 columnas y sus 666 filas. |
| REQ-3 | `test_powerbi_contrato.py::test_anexo_regional_por_nombre_con_el_cierre_real` | Al anexar por encabezado los libros reales: **17 columnas, 857 filas**. Ecuador aparece una vez (666 URL nulas); las otras 191 filas conservan todos sus valores. |

## Comparación con el origen

Al regenerar desde `data/master.csv` se compararon **todos** los encabezados y valores de las primeras 16 columnas contra los Excel anteriores, y la nueva columna contra la secuencia de URL de cada país/empresa en el master. Resultado: **16 libros, 191 → 191 filas, 191 URL coincidentes** (Honduras 35, México 151, Panamá 5). Nicaragua sigue sin filas publicadas.

Ejemplos: [Nicovita Classic Engorde (HN)](https://nicovita.com/productos/nicovita-classic-engorde-honduras/), [Bumper Crop (MX)](https://vimifos.com/producto/bumper-crop), [MateMAX (PA)](https://seatechpanama.com/matemax/).

## Alcance de la prueba de Power BI

Se contrastó el anexo con la semántica documentada de [`Table.Combine`](https://learn.microsoft.com/es-es/powerquery-m/table-combine) y se reprodujo la unión por nombre con pandas leyendo la hoja `datos` de cada libro. No se ejecutó Power BI Desktop en Linux. [Guía para reproducirlo en Desktop](../../../docs/powerbi.md).

Suite completa: `.venv/bin/python -m pytest -q` — **380 pruebas aprobadas**.
