"""R18.1: SKUs Skretting de «Cuadro competidores Tabla» del pasante."""
import pytest

from conftest import FIXTURES

import ecuador_comercial as ec
import schema

CUADRO = FIXTURES / "ecuador_comercial" / "cuadro_skretting.xlsx"
HOJA = "Cuadro competidores Tabla"


@pytest.fixture(scope="module")
def filas():
    return list(ec.leer_skretting(CUADRO))


def sku(filas, linea, tipo, talla, prot):
    fila, = [r for r in filas if (r["nombre_producto"], r["tipo_presentacion"],
                                  r["tamano_pellet_mm"], r["proteina_pct"]) == (linea, tipo, talla, prot)]
    return fila


def test_req1_una_fila_por_sku(filas):
    assert len(filas) == 29
    assert {r["nombre_producto"] for r in filas} == {
        "Elevia", "Lorica", "Masterline", "Optiline", "Setline", "Wellness"}
    assert all((r["pais"], r["empresa"]) == ("ecuador", "Skretting") for r in filas)


def test_req2_atributos_propios_de_skretting(filas):
    # Fila 4: Nicovita Origin 0,8 mm 45 % ↔ Wellness Micro Extruido 0,8 / 42.
    assert sku(filas, "Wellness", "Microextruido", "0.8", 42)
    assert sku(filas, "Masterline", "Pellet", "1.8", 28)
    assert sku(filas, "Masterline", "Pellet", "1.8", 35)
    elevia = sku(filas, "Elevia", "Microextruido", "0.01-0.1", 60)
    assert (elevia["particula_min_mm"], elevia["particula_max_mm"]) == (0.01, 0.1)
    assert sku(filas, "Elevia", "Microextruido", "0.35", 60)


def test_req3_etapas_y_salud(filas):
    masterline = sku(filas, "Masterline", "Extruido", "0.8", 35)
    assert {e for e in schema.ETAPAS if masterline[f"etapa_{e}"]} == {"precria", "post_transferencia"}
    assert masterline["etapa_skt"] == schema.etapa_skt_from_row({"precria", "post_transferencia"}, "0.8")
    lorica = sku(filas, "Lorica", "Extruido", "1.2", 42)
    assert lorica["es_producto_de_salud"] is True and lorica["etapa_post_transferencia"] is True
    solo_salud = sku(filas, "Lorica", "Extruido", "0.8", 42)
    assert solo_salud["es_producto_de_salud"] is True
    assert all(solo_salud[c] is None for c in schema.ETAPA_COLUMNS)


def test_req4_origen_por_fila(filas):
    masterline = sku(filas, "Masterline", "Extruido", "0.8", 35)["_fuentes"]
    assert f"pasante:{HOJA}!2" in masterline
    assert all(o.startswith(f"pasante:{HOJA}!") for r in filas for o in r["_fuentes"])
    assert sum(len(r["_fuentes"]) for r in filas) == 131 - 11  # 11 filas «Ninguno»


def test_req5_pasante_nuevo_y_reporte_renombrado():
    assert ec.PASANTE.name == "(BI)2026 data comparativa por SKU y competidores.xlsx"
    filas = list(ec.leer_pasante(ec.PASANTE))
    assert filas and all(o.startswith("pasante:REPORTE DE COMPETENCIA!") for r in filas for o in r["_fuentes"])
