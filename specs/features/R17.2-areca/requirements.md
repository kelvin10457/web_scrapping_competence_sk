# R17.2 — ARECA (Honduras)

> Roadmap: [R17.2](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
ARECA (Vitali Alimentos, Guatemala) tiene la **Distribuidora ARECA Honduras, S.A. de C.V.** en Choluteca, según su [portada](https://areca.com.gt/), y publica una página por línea de camarón con un «Análisis proximal garantizado» por dieta: [Camarón (CHT)](https://www.areca.com.gt/producto-camaron-cht/) y [Camarón SHT](https://www.areca.com.gt/camaronsht/), de 25 a 40 %. Con la decisión del usuario del 2026-12-02 (distribuidora en el país + ficha por producto, como en R15.2), alcanza para generar filas. El análisis de cada dieta es una imagen PNG con fondo transparente. Hoy no hay filas de ARECA.

## Requisitos
- **REQ-1:** El scraper verifica que la portada siga listando «Distribuidora ARECA Honduras» con dirección en Choluteca; si no, falla con un error claro y no genera filas. Lee las dos páginas de producto y pasa por OCR (fondo blanco detrás de la transparencia) sus imágenes de tabla.
- **REQ-2:** Las imágenes cuyo OCR dice «Proteína cruda mínima» son las fichas de análisis; se emparejan en orden con los títulos «CAMARÓN NN%» / «CAMARÓN SHT NN%» de la página (la tabla de alimentación, que no lo dice, se descarta). Si la cantidad de títulos y de fichas no coincide, falla. Resultado: 6 filas CHT + 6 SHT = 12, con `nombre_producto` = «Camarón NN%» y «Camarón SHT NN%».
- **REQ-3:** `proteina_pct` = la «Proteína cruda mínima» de la ficha (acepta el valor sin «%»); si no coincide con el NN% del título, se resuelve con `reglas_titulo_vs_analisis` y queda en `_conflictos.csv`. Si el OCR no lee el valor, se usa el del título como único candidato.
- **REQ-4:** `tipo_presentacion` = Pellet si la página de la línea dice «alimento peletizado» (CHT) o si el [catálogo](https://www.areca.com.gt/camaron/) la lista en «Líneas disponibles de alimentos peletizado» (SHT); si no, vacío; tamaño, empaque y etapas vacíos (`_etapas_detectadas=True`: la tabla de alimentación por peso no se puede atribuir a una sola dieta); `empresa` = «ARECA»; `pais` = honduras; `fuente_url` = la página de la línea; `run()` registrado como `honduras/areca`.

## Fuera de alcance
- Grain Meal y Grain Pellet (8 % de proteína; aportan carbohidratos a la columna de agua, no son dietas).
- Líneas IM, Plus, Premium (extruido) y Camarón Max: no tienen ficha publicada.
- Nicaragua y Panamá: la portada tiene el rótulo pero no nombra un distribuidor.

## Restricciones de la constitución que más pesan acá
- Vacío antes que inferir (tamaño y etapa por la tabla de alimentación).
- Conflicto título/análisis → `resolver_campo` y `_conflictos.csv`.
- `empresa` = fabricante (ARECA); la distribuidora hondureña es la evidencia de oferta local.
