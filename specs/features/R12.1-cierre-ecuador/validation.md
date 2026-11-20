# R12.1 — Validación del cierre de Ecuador

| Requisito | Comprobación | Resultado |
|---|---|---|
| REQ-1: identidad de los archivos y contrato | `tests/test_cierre_ecuador.py::test_cierre_aprobado_conserva_identidad_y_contrato` compara SHA-256, archivos presentes, hoja `datos`, encabezado, filas por libro, país y empresa. El manifiesto se obtuvo de los originales ya aprobados en `contexto_para_verificar/carga_nueva/`. | 6 de 6 libros idénticos. |
| REQ-2: aislamiento al publicar | `tests/test_cierre_ecuador.py::test_publicar_y_limpiar_otros_paises_respeta_el_cierre` exporta los CSV reales de Honduras/Nicovita y Panamá/NasaFeed en un árbol temporal, comprueba el archivo publicado, la limpieza de un libro obsoleto y las huellas de la copia del cierre tras cada publicación. | La publicación y la limpieza no alteran el cierre. |

**Conteo original → versionado:** Agripac 95 → 95; BioMar 133 → 133; Cargill 99 → 99; HAID 88 → 88; Nicovita 104 → 104; Skretting 147 → 147. Total: 666 → 666. Esta fase no extrae productos: su referencia son los seis libros verificados, no una nueva consulta a las webs.

**Prueba focalizada:** falló inicialmente por ausencia del manifiesto; al incorporarlo, `pytest -q -x tests/test_cierre_ecuador.py` dio **2 passed**.

**Suite completa al cierre (2026-11-20):** `.venv/bin/python -m pytest -q` → **374 passed**.
