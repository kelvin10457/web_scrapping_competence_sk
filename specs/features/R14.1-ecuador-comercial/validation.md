# Verificación de Ecuador — 2026-12-01

Se reconstruyó `data/cierres/ecuador/` desde las siete fuentes individuales de `data/processed/ecuador/` y `reporte_viejo` del Excel original. No se leyó el RSU, el maestro enriquecido, la carga de la GUI ni el cierre de noviembre para construir filas. Un producto presente también en el registro entra únicamente por evidencia independiente.

**282 filas en 10 libros:** 118 respaldadas solo por el scraper, 65 solo por el pasante y 99 por ambos. Es evidencia de catálogo o del relevamiento del pasante, no un conteo de ventas ni una garantía de disponibilidad actual. No hay Skretting en estas dos fuentes. El expediente de R12.1 y su manifiesto describen la carga anterior.

## Prueba contra las fuentes

| Fuente | Comprobación |
|---|---|
| [HAID](https://www.haid.com.ec/productos) | Nueve tarjetas del listado apuntan a seis páginas. Se descargaron los seis PDF: idénticos byte a byte a las copias previas. En las páginas, la tabla de uso añade **Starter** 0.3 y 0.6 mm al 42 %, y 0.8 mm al 35 %; **Fitness**, **Happiness** y **Happiness Plus**, cada una a 2.0 mm al 30 %. La tabla de **Speed** confirma 1.2/1.6/2.0 mm al 37 %, sin SKU extra al 42 %. **Starter Pro**: la descripción comercial especifica microextruido. Resultado: 22 filas web, 26 tras conciliar las presentaciones del pasante. |
| [Agripac](https://agripac.com.ec/productos/royal-pepper-protein/) | 38 filas. Se recuperaron los rangos de `Subtipo` publicados en micras. Royal Pepper Protein: 30–70 µm = 0.03–0.07 mm; el [distribuidor](https://agrizon.com/en/products/royal-pepper-protein-1lt.js) confirma 11 % en la descripción. Royal Seafood 5-50 dice «50-50 micras» en `Subtipo`: se registra el conflicto y queda vacío. |
| Otras cinco fuentes | Se ejecutaron los módulos con su política normal de caché. Coincidencia campo a campo con los CSV anteriores, salvo la fecha de extracción: Aquaxcel 37, BioMar 17, Megasupply 2, Prilabsa 49 y Nicovita 57. Son filas antes de filtrar y conciliar. |

## Cómo comprobar la carga

- [Origen de cada fila](../../../data/cierres/evidencia_ecuador/origenes.csv): clave `libro, fila_excel`; la URL apunta a la fuente comercial y `reporte_viejo!N` a la fila original. Los complementos de Agrizon en Agripac se detallan en [`_conflictos.csv` del scraper](../../../data/processed/ecuador/_conflictos.csv).
- Para conciliar se normalizan grafías, se mantienen códigos de variante y se comparan tamaño, proteína y tecnología. Una fila incompleta sólo se integra a una más específica si hay una única coincidencia compatible. Presentaciones distintas permanecen separadas. Las grafías sin equivalencia demostrada pueden seguir separadas. Discrepancias de atributos: [bitácora del cierre](../../../data/cierres/evidencia_ecuador/_conflictos.csv).
- Se excluyen ingredientes, aditivos, quistes y biomasa natural. **Shrimp Meal Starter 55-15** y **Pre-Mix PL Raceway 40-9** sí son dietas, según las pp. 12–13 del PDF de Prilabsa. La entrada del pasante «Advance Feed» nombra al distribuidor sin talla: la línea se publica bajo Mackay con las tallas del catálogo. «Flake Negro (Zeiler)» no aporta evidencia suficiente para reasignar la ficha de Mackay a Zeigler. Una fila Agripac sin SKU no se asigna a Royal Pepper por proximidad.
- Control de origen: 174 filas distintas de `reporte_viejo` aportan evidencia; 33 no se incorporan (incluida una línea vacía). En los diez libros se verificaron los tipos reales de celda, incluida la distinción entre vacío y booleano.
- Suite completa: `.venv/bin/python -m pytest -q` → **399 pruebas pasaron**.
