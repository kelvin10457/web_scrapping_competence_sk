"""R16.2: Nutrimentos Acuícolas Azteca (México), página de la planta."""
from datetime import date

from conftest import FIXTURES
from paises.mexico import azteca_parser as parser

URL = "https://aztecamexico.mx/planta-de-produccion/"
HTML = (FIXTURES / "azteca_mx" / "planta-de-produccion.html").read_text(encoding="utf-8")


def _rows():
    return {r["nombre_producto"]: r for r in parser.parse_page(URL, HTML)}


def _etapas(r):
    return {k[len("etapa_"):] for k, v in r.items() if k.startswith("etapa_") and v}


# REQ-1
def test_req1_una_fila_por_tarjeta():
    rows = parser.parse_page(URL, HTML)
    assert [r["nombre_producto"] for r in rows] == [
        "Alimento Iniciador", "Alimento Crecimiento", "Alimento Engorde Premium"]
    assert {r["empresa"] for r in rows} == {"Nutrimentos Acuícolas Azteca"}


# REQ-2
def test_req2_proteina_y_saco():
    rows = _rows()
    assert [(r["proteina_pct"], r["empaque_kg"]) for r in rows.values()] == [
        (40, "25"), (35, "40"), (None, "40")]


# REQ-3
def test_req3_etapas_tipo_y_vacios():
    rows = _rows()
    assert _etapas(rows["Alimento Iniciador"]) == {"larva", "precria"}
    assert _etapas(rows["Alimento Crecimiento"]) == set()
    assert _etapas(rows["Alimento Engorde Premium"]) == {"engorde"}
    assert [r["tipo_presentacion"] for r in rows.values()] == ["Micropellet", None, None]
    for r in rows.values():
        assert r["tamano_pellet_mm"] is None
        assert r["fuente_url"] == URL
        assert r["fecha_extraccion"] == date.today().isoformat()
        assert r["_etapas_detectadas"] is True


# REQ-4
def test_req4_registrado_y_run(monkeypatch):
    import fuentes
    from paises.mexico import azteca, azteca_scraper
    assert ("mexico", "azteca") in fuentes.listar()
    monkeypatch.setattr(azteca_scraper, "fetch", lambda url, session=None: HTML)
    assert len(azteca.run()) == 3
