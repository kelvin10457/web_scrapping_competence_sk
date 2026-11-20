# R12.2 — Plan

1. Guardar el HTML real de Sea Technology en `tests/fixtures/seatech_matemax.html`; contrastar con el fixture PGA de R8.9. Escribir primero `tests/test_farallon.py` y comprobar el fallo.
2. Añadir scraper, parser y `run()` en `src/paises/panama/`. Registrar la fuente en Panamá, `fuentes.py` y `ScraperCompetencia.spec`.
3. Ejecutar las pruebas focalizadas y `src/pipeline.py --pais panama --empresa farallon`. Validar las cinco filas panameñas con las tres fichas reales y la identidad de los seis libros cerrados.
4. Documentar el contraste en `validation.md` y en el README del país. Suite completa, cierre en el roadmap y commit. El esquema y los patrones vigentes bastan.
