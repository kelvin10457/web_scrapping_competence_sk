# R16.1 — Yorba (México)

> Roadmap: [R16.1](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
Yorba Alimentos Balanceados (Culiacán, Sinaloa) publica en una sola página HTML su alimento para camarón: Migaja Estándar/Plus y Micropellet Estándar/Plus, cada uno en varios % de proteína. Hoy no hay filas de Yorba.

## Requisitos
- **REQ-1:** El parser toma solo los bloques de la sección PRODUCTOS cuyo título es Migaja o Micropellet. Pulido y Cascarilla de arroz (subproductos) y Diatosil (producto para el estanque) no generan filas.
- **REQ-2:** Cada % de proteína es una variante: una fila por (producto, proteína), con `nombre_producto` = «<Producto> <NN>%» y `proteina_pct` numérico. Un % repetido dentro del mismo bloque (40 % dos veces en Migaja Estándar) genera una sola fila. Total: 14 filas.
- **REQ-3:** `empresa` = «Yorba»; `tipo_presentacion` = título normalizado con `schema.normalize_presentacion` («Migaja» / «Micropellet», fuera de la lista oficial: los avisa R3.4); `tamano_pellet_mm`, `empaque_kg` y las `etapa_*` quedan vacías (la página no las publica); `fuente_url` = URL de la página; `fecha_extraccion` = hoy.
- **REQ-4:** `run()` está registrado en `paises.mexico.FUENTES` como `yorba` y devuelve las filas del scraper + parser.

## Fuera de alcance
- Deducir etapa por el tipo (migaja → post-larva) o el tamaño: no se infiere.
- Diatosil, Pulido y Cascarilla de arroz.

## Restricciones de la constitución que más pesan acá
- Vacío antes que inferir (etapas, tamaño, saco).
- Normalizar en el parser con `schema.normalize_proteina` y `schema.normalize_presentacion`.
