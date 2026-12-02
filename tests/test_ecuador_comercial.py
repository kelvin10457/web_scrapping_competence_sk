import pytest

from conftest import FIXTURES
from paises.ecuador import haid_parser
from paises.ecuador import agripac_parser

MUESTRA = FIXTURES / "ecuador_comercial"


def test_subtipo_royal_pepper_se_convierte_en_mm():
    assert agripac_parser._tamano_mm("Royal Pepper Protein", "Subtipo 30-70 micras") == "0.03-0.07"


@pytest.mark.parametrize("slug,talla,grado", [
    ("starter", "0.8", 35), ("fitness", "2.0", 30), ("happiness", "2.0", 30),
])
def test_tabla_actual_no_hereda_atributos_de_otra_ficha(slug, talla, grado):
    filas = haid_parser.parse_product(f"https://www.haid.com.ec/{slug}/",
                                      (MUESTRA / f"{slug}.html").read_text(encoding="utf-8"), None)
    fila, = [r for r in filas if (r["tamano_pellet_mm"], r["proteina_pct"]) == (talla, grado)]
    assert fila["empaque_kg"] is None and fila["tipo_presentacion"] is None


def test_pasante_lee_porcentaje_y_no_mezcla_presentaciones():
    import ecuador_comercial as ec
    filas = list(ec.leer_pasante(MUESTRA / "pasante_muestra.xlsx"))
    classic = next(r for r in filas if r["nombre_producto"] == "Classic Pre Cría")
    assert (classic["proteina_pct"], classic["tamano_pellet_mm"]) == (35, "0.8")
    assert not any("artemia cysts" in r["nombre_producto"].lower() for r in filas)
    separados = ec.conciliar([classic, dict(classic, tipo_presentacion="Pellet")])
    assert len(separados) == 2


def test_conciliacion_no_elige_talla_o_grado_por_parecido():
    import ecuador_comercial as ec
    base = next(ec.leer_pasante(MUESTRA / "pasante_muestra.xlsx"))
    parcial = dict(base, proteina_pct=None)
    otro = dict(base, proteina_pct=42)
    assert len(ec.conciliar([base, otro, parcial])) == 3
    unica, = ec.conciliar([base, parcial])
    assert unica["proteina_pct"] == 35 and len(unica["_fuentes"]) == 2
