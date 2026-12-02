# R16.2 — Nutrimentos Acuícolas Azteca (México)

> Roadmap: [R16.2](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
Nutrimentos Acuícolas Azteca (Tlaquepaque, Jalisco) publica en su [página de la planta](https://aztecamexico.mx/planta-de-produccion/) tres alimentos para camarón en tarjetas `.product-card`: Iniciador, Crecimiento y Engorde Premium. Hoy no hay filas de Azteca.

## Requisitos
- **REQ-1:** Una fila por tarjeta `.product-card` (3 filas), con `nombre_producto` = `<h3>` («Alimento Iniciador», «Alimento Crecimiento», «Alimento Engorde Premium») y `empresa` = «Nutrimentos Acuícolas Azteca».
- **REQ-2:** `proteina_pct` sale del «(NN%…)» de la tarjeta con `schema.normalize_proteina` (Iniciador 40, Crecimiento 35); Engorde Premium no publica proteína → vacío. `empaque_kg` sale de «Saco de NN Kg» (25, 40, 40).
- **REQ-3:** Las etapas salen de `schema.detectar_etapas` sobre la tarjeta (título, rótulo de etapa y descripción): Iniciador → larva y precría («Larva», «siembra»); Crecimiento → ninguna («Desarrollo» no nombra etapa); Engorde Premium → engorde. `tipo_presentacion` = «Micropellet» solo donde la tarjeta dice «Micro-pellets» (Iniciador); en las otras, vacío. `tamano_pellet_mm` vacío. `fuente_url` = URL de la página.
- **REQ-4:** `run()` registrado en `paises.mexico.FUENTES` como `azteca`.

## Fuera de alcance
- Tomar «Extruido» del texto general de la planta («Tecnología de Extrusión»): no está atado a una tarjeta.
- Proteína de Engorde Premium.

## Restricciones de la constitución que más pesan acá
- Vacío antes que inferir.
- Normalizar en el parser con funciones de `schema.py`.
