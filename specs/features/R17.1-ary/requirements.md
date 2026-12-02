# R17.1 — ARY Agroindustrial (México)

> Roadmap: [R17.1](../../roadmap.md) · Estado: se marca solo en el roadmap

## Contexto
ARY Agroindustrial (Grupo Río Yaqui, Cd. Obregón, Sonora) fabrica alimento para camarón. En R16.5 sus dos páginas de cultivo daban 404 y Wayback no tenía copia. En R17.1 se vio que el 404 viene del `.htaccess` (los enlaces permanentes de WordPress están rotos): las mismas páginas responden 200 con la consulta nativa de WordPress `/?pagename=<slug>`. Cada página tiene una pestaña por dieta («Camarón 40/9», «Camarón 35/8», …) con proteína mínima y un enlace «Descargar ficha técnica». Hoy no hay filas de ARY.

## Requisitos
- **REQ-1:** El scraper lee `https://aryagroindustrial.com/?pagename=cultivo-semi-intensivo` y `…=cultivo-intensivo` y baja las fichas PDF enlazadas, que lee con `extract_pdf_text`. Si una página no trae la sección de pestañas, falla con un error claro.
- **REQ-2:** Una fila por pestaña y por página: 6 en semi intensivo (40/9, 35/8, 35/7, 30/7, 28/7, 25/7) y 5 en intensivo (de 35/8 a 25/7), 11 en total. `nombre_producto` = «Camarón NN/G Cultivo semi intensivo» o «… Cultivo intensivo»; `proteina_pct` = el «Mínimo NN%» de la fila Proteína.
- **REQ-3:** La ficha enlazada se usa solo si su «Nombre del producto» lleva la misma relación NN/G que la pestaña (varias pestañas enlazan por error la ficha del 40/9 Starter). De la ficha válida salen `tamano_pellet_mm` (el «N MM» del nombre: 1.8, 2 y 2.4) y `tipo_presentacion` (Micropellet, Pellet; «Starter» es una etapa, no una presentación → vacío). Sin ficha válida, ambos quedan vacíos. Si la proteína de la ficha difiere de la página, se resuelve con `resolver_campo` y queda en `_conflictos.csv`.
- **REQ-4:** `empaque_kg` = 25 («Sacos de polipropileno de 25 kg», en ambas páginas); etapas vacías con `_etapas_detectadas=True` (la tabla por peso del camarón no se puede asociar con certeza a cada pestaña); `empresa` = «ARY Agroindustrial»; `fuente_url` = la página `?pagename=`; `run()` registrado como `ary`.

## Fuera de alcance
- Grasa, ceniza, humedad y fibra (el esquema no tiene esas columnas).
- La tabla de presentaciones por peso del camarón (sus columnas no coinciden con las pestañas).

## Restricciones de la constitución que más pesan acá
- Vacío antes que inferir: no se asocia la ficha equivocada ni la etapa por gramos.
- Bloqueo esquivado sin herramientas prohibidas (consulta nativa de WordPress).
