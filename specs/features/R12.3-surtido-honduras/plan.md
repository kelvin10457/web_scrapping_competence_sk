# R12.3 — Plan de verificación documental

## Archivos que se tocan
- `src/paises/honduras/README.md`: fuentes y cruce de variantes.
- `specs/features/R12.3-surtido-honduras/`: criterios y validación; `specs/roadmap.md`: estado.

## Pasos
1. REQ-1: cotejar las tres fichas del fabricante con el catálogo de Bio Larva y buscar referencias locales por código; contar variantes respaldadas sobre 12.
2. REQ-2: comprobar la ficha oficial de Aquafeed, buscar su catálogo y distinguir especies y mercado de destino.
3. REQ-3: verificar los enlaces y que el diff de la fase sólo incluya documentación. No hay parser ni salida del pipeline que probar.
4. Registrar los cotejos en `validation.md`. Si falta evidencia local, indicar cómo obtenerla antes de cerrar.

## ¿Cambia la constitución?
No.
