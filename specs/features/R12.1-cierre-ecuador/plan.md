# R12.1 — Plan

1. Reutilizar los libros verificados y un CSV real de cada país actualizable como fixtures; no duplicarlos en `tests/fixtures/`.
2. Fijar en un test el contrato y las huellas del cierre. En otro, ejecutar la publicación real en un árbol temporal con un archivo obsoleto y comprobar antes/después.
3. Obtener el manifiesto del original aprobado, no de la salida sometida a prueba. Versionar los seis libros fuera de `data/powerbi/` y documentar la combinación de las dos fuentes.
4. Correr el test de fase y la suite, documentar los resultados y cerrar en el roadmap. No se necesita correr un scraper para verificar una publicación.

Constitución: `mission.md` y `tech-stack.md` recogen la excepción de Ecuador; las 16 columnas conservan los mismos tipos. Instrucciones de carga: `docs/powerbi.md`.
