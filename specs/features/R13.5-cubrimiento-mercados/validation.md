# R13.5 — Contraste de cobertura, 23 de noviembre de 2026

**No se acreditan dos rondas sin novedades.** En la ronda comercial, el catálogo de Nutrimentos Acuícolas Azteca ofrece tres alimentos para camarón ausentes de la salida mexicana. El resultado es un hallazgo documentado, no tres filas publicadas. [Criterio de cierre y estado](../../roadmap.md).

## Punto de comparación: qué recibe Power BI

Se leyeron los `.xlsx` de los cuatro países en la salida versionada del padre `f17549d`, sin ejecutar el pipeline. Para reproducir el conteo: abrir `data/powerbi/<pais>/*.xlsx`, hoja `datos`, contar las filas no vacías después del encabezado y agrupar por `pais` y `empresa`. Para comparar líneas se usaron `nombre_producto` y `fuente_url`: una variante puede ocupar una fila sin constituir una línea nueva.

| País | Libros | Filas | Empresa (filas) |
|---|---:|---:|---|
| [México](../../../data/powerbi/mexico/) | 13 | 162 | AQUATEC 11, Api-Aba 3, Bernaqua 11, Biogrow 7, Cargill 14, El Pedregal 36, Epicore 5, Nicovita 26, Nutrimar 6, Reed Mariculture 5, Skilla 4, Vimifos 21, Zeigler 13 |
| [Honduras](../../../data/powerbi/honduras/) | 1 | 35 | Nicovita 35 |
| Nicaragua | 0 | 0 | No existe `data/powerbi/nicaragua/`. No se le imputan las filas hondureñas. |
| [Panamá](../../../data/powerbi/panama/) | 3 | 5 | Farallon Aquaculture 1, Italcol 1, NasaFeed 3 |

## Ronda 1 — Registros y autoridades

| País | Fuente consultada | Contraste con la salida |
|---|---|---|
| México | SENASICA, [Productos regulados y registrados, julio de 2024](https://www.agricultura.gob.mx/sites/default/files/sagarpa/document/2024/07/05/2209/08072024-productos-regulados-registrados.xlsx), copia local `data/raw/senasica/productos_regulados_registrados.xlsx`. El [CSV del proyecto](../../../data/registros_oficiales.csv) contiene 143 filas `senasica,mexico`. | Agribrands Purina figura con AQUAXCEL CAMARONES STARTER 4509 (A-037/2013-008); la empresa ya está en Power BI como Cargill, pero el registro histórico no prueba que ese SKU siga en venta. OROMAR CAMARON 30 y 35 (A-314/2021-003 y -002) están en el padrón; no hay libro de Oromar. Ya eran candidatas en [R7.2](../R7.2-senasica-competidores/validation.md). |
| Honduras | [Funciones de SENASA](https://senasa.gob.hn/web/que-es-senasa/) y [directorio de exportadores de la SDE, 2023](https://sde.gob.hn/wp-content/uploads/2023/10/DIRECTORIO-EXPORTADORES-2023-ESP.pdf), sección «Alimentos para animales», consultados en texto indexado. | SENASA tiene competencia sobre alimentación animal; el directorio identifica a Aquafeed y alimento balanceado para camarones **de exportación**. Ninguna de estas fuentes enumera SKU a la venta en Honduras. No contradicen las 35 filas de Nicovita ni prueban que cubran el mercado. |
| Nicaragua | IPSA, [Registro y Control de Insumos Pecuarios](https://www.ipsa.gob.ni/SALUD-ANIMAL/Registro-y-Control-de-Insumos-Pecuarios), texto indexado: trámites de registro y renovación de alimentos e inspección de establecimientos. | La página describe el procedimiento. No se obtuvo de ella un padrón con producto, titular y vigencia que contrastar con una oferta local. Cero libros no significa cero fabricantes. |
| Panamá | MIDA: [listado nacional, pp. 1 y 4](https://mida.gob.pa/wp-content/uploads/2023/08/Alimentos-nacionales-vigentes-2026-1.pdf) y [PGA, p. 3](https://mida.gob.pa/wp-content/uploads/2026/01/Alimentos-registrados-en-PGA.pdf); se leyeron las [copias versionadas](../../../tests/fixtures/mida/). | AQUANASA 25/30/35, titular Nutrición Animal, RA-2278/2279/2280-25: tres filas de NasaFeed. MATEMAX, titular Farallon Aquaculture, RA-2550-25 hasta **2030-12-09**: una fila MateMAX, aunque el CSV de registros diga `sin_match`. EXCELLENT CAMARÓN, Avícola Grecia, RA-2447-23 hasta **2028-04-10**: sin fila. La quinta fila comercial es AQUACAMARON 35 de Italcol. |

**Resultado:** el padrón y la oferta comercial no son intercambiables. Para Honduras y Nicaragua se identificó la autoridad, pero no se cotejó una lista de productos por país; esta ronda no acredita ausencia de novedades en los cuatro mercados.

## Ronda 2 — Fabricantes y distribuidores

Se buscaron alimentos para camarón por país y se contrastaron catálogos y fichas con los libros anteriores. Las fuentes son las empresas que publican las ofertas, no el buscador. Se distingue la consulta directa de la evidencia conservada en fases previas.

| País | Empresa o canal; fuente | Producto y resultado |
|---|---|---|
| México | Nutrimentos Acuícolas Azteca, [planta de producción](https://aztecamexico.mx/planta-de-produccion/), consulta directa, sección «Nuestras Versiones de Alimento» y oficina comercial en Jalisco. | **Alimento Iniciador** (40 %, saco 25 kg), **Alimento Crecimiento** (35 %, saco 40 kg) y **Alimento Engorde Premium** (saco 40 kg). Ninguna de las tres referencias ni la empresa aparece en los libros mexicanos. La fuente invita a adquirir el alimento; no se pidió cotización. |
| México | [Aquaxcel México](https://aquaxcel.com/productos/mexico/) es la fuente de `Cargill.xlsx`. Para Bernaqua se cotejaron las [fichas conservadas de ADM/Malta Texo](../../../tests/fixtures/bernaqua_mx/) y la [selección por producto](../R13.1-bernaqua-mexico/validation.md). | AQUAXCEL PRE STARTER 42% SMARTSHIELD ya figura bajo Cargill. En Bernaqua coinciden MeM Camarón 56 %, Royal Caviar 55 % y Royal Seafood 54 %. Ocho referencias en once filas; Artemia Cysts repite la ficha de BioSpheres y no se cuenta. |
| Honduras | [Nicovita Classic Engorde](https://nicovita.com/productos/nicovita-classic-engorde-honduras/) es fuente de filas del libro hondureño. Se cotejó también el [catálogo regional de Servigroup conservado en R13.2](../../../tests/fixtures/inve_servigroup_hn/) y el [canal hondureño documentado](../R13.2-inve-honduras/validation.md). | INVE vía Servigroup: Frippak Fresh, Frippak PL Feeds, Frippak Raceway y BREED-S FRESH están documentadas, sin fila hondureña. Hay además fichas regionales de [Lansy Shrimp Flake](https://servigroups.com/product/lansy-shrimp-flake/) y [EPAC BLACK](https://servigroups.com/product/epac-black/); no se acreditó el surtido hondureño de esas dos referencias. |
| Nicaragua | [Evidencia previa de R13.3](../R13.3-nicaragua/validation.md): directorio de Zeigler (Prilacentro), entidad local de [Servigroup](https://servigroups.com/sobre-nosotros/) y presencia de Megasupply. La reconsulta del directorio de Zeigler no respondió. | Canal o presencia local, sin dieta identificada por referencia para Nicaragua. Sahlman ofrece camarón entero y cola; no son alimentos para camarón. La referencia a Camarones Nica tampoco identifica pienso. No hay filas con las que equipararlos. |
| Panamá | [Sea Technology](https://seatechpanama.com/matemax/), consulta directa; [catálogo de Prilabsa](../../../tests/fixtures/panama/CATALOGO_PRODUCTOS_OCTUBRE_PRILABSA_2025.pdf) y [contraste de R13.4](../R13.4-panama/validation.md). | La ficha comercial de MateMAX describe una dieta extruida para reproductores: coincide con la única fila de Farallon; los tres empaques no crean líneas. El catálogo de Prilabsa identifica oficina en Pacora y referencias Zeigler (p. ej., EZ LARVA), pero no indica inventario por sede ni acredita exclusividad en Panamá. No hay filas Zeigler en este país. |

**Resultado:** Azteca invalida el resultado «sin líneas nuevas». La comparación se hizo contra empresas y productos, no contra el número de archivos modificados.

## Candidatas sin oferta local suficientemente identificada

| País | Empresa / canal | Evidencia y pendiente |
|---|---|---|
| México | Oromar; Mega-Supply vía Grupo Acuícola Mexicano | Para Oromar falta oferta comercial actual (registros arriba). El [catálogo del grupo](https://www.grupoacuicolamexicano.com.mx/productos) menciona «Alimento Fresco MEGA-SUPPLY», sin una referencia concreta. Ninguna tiene libro mexicano. |
| Honduras | Aquafauna / Bio Larva; Cargill / ALCON | El [directorio de Aquafauna](https://aquafauna.com/distributors/honduras) identifica al distribuidor, no cuáles de sus 12 variantes ofrece ([contraste local](../../../src/paises/honduras/README.md)). La [página hondureña de Cargill](https://www.cargill.com.hn/) menciona camarón bajo ALCON en el texto indexado; falta nombre de dieta local. Sin filas de estas empresas. |
| Nicaragua | Cargill / Purina | El texto indexado de [Cargill Nicaragua](https://www.cargill.com/worldwide/nicaragua-es) menciona camarón entre las especies de Purina (lectura directa: 403). Una [noticia de 2023](https://nicaraguainvestiga.com/economia/107092-cargill-nicaragua-ipsa) informa de la cancelación de registros de alimentos para camarón. Ninguna de las dos fuentes acredita la oferta actual de un SKU. |
| Panamá | Avícola Grecia; Zeigler / Prilabsa | Para EXCELLENT CAMARÓN solo se acreditó el registro. Para las referencias regionales de Zeigler falta oferta panameña por producto. Ninguna tiene fila panameña. |

El cierre anterior mencionaba también Biocat en México y Cargill en Panamá. No se obtuvo una fuente que identifique una oferta local de alimento para camarón en esos dos casos; no se cuentan como empresas verificadas ni como prueba de ausencia.

## Comprobación

`.venv/bin/python -m pytest -q tests/test_bernaqua.py tests/test_inve_servigroup_hn.py tests/test_r13_4_panama.py tests/test_farallon.py tests/test_registros_mida.py` → **27 pruebas pasaron**. Comprueban la lectura de las fuentes conservadas; el criterio de las dos rondas se evalúa con los hallazgos anteriores.
