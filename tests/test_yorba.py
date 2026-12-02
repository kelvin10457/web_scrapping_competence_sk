"""R16.1: Yorba (México), catálogo HTML servicios-y-productos."""
from datetime import date

from conftest import FIXTURES
from paises.mexico import yorba_parser as parser

URL = "https://yorbaalimentosbalanceados.com/servicios-y-productos.html"
HTML = (FIXTURES / "yorba_mx" / "servicios-y-productos.html").read_text(encoding="utf-8")


def _rows():
    return {r["nombre_producto"]: r for r in parser.parse_page(URL, HTML)}


# REQ-1
def test_req1_solo_migaja_y_micropellet():
    nombres = _rows()
    assert {n.rsplit(" ", 1)[0] for n in nombres} == {
        "Migaja Estándar", "Migaja Plus", "Micropellet Estándar", "Micropellet Plus"}
    assert not any(p in n.casefold() for n in nombres for p in ("diatosil", "pulido", "cascarilla"))


# REQ-2
def test_req2_una_fila_por_proteina_sin_repetidos():
    rows = parser.parse_page(URL, HTML)
    assert len(rows) == len({r["nombre_producto"] for r in rows}) == 14
    por_producto = {}
    for r in rows:
        por_producto.setdefault(r["nombre_producto"].rsplit(" ", 1)[0], []).append(r["proteina_pct"])
    assert por_producto == {
        "Migaja Estándar": [40, 35, 30],
        "Migaja Plus": [40, 35, 30, 25],
        "Micropellet Estándar": [40, 35, 30],
        "Micropellet Plus": [40, 35, 30, 25],
    }
    assert _rows()["Micropellet Plus 25%"]["proteina_pct"] == 25


# REQ-3
def test_req3_campos_y_vacios():
    rows = _rows()
    assert rows["Migaja Plus 35%"]["tipo_presentacion"] == "Migaja"
    assert rows["Micropellet Estándar 30%"]["tipo_presentacion"] == "Micropellet"
    for r in rows.values():
        assert r["empresa"] == "Yorba"
        assert r["fuente_url"] == URL
        assert r["fecha_extraccion"] == date.today().isoformat()
        assert r["tamano_pellet_mm"] is None and r["empaque_kg"] is None
        assert all(v is None for k, v in r.items() if k.startswith("etapa_"))
        assert r["_etapas_detectadas"] is True


# REQ-4
def test_req4_registrado_y_run(monkeypatch):
    import fuentes
    from paises.mexico import yorba, yorba_scraper
    assert ("mexico", "yorba") in fuentes.listar()
    monkeypatch.setattr(yorba_scraper, "fetch", lambda url, session=None: HTML)
    assert len(yorba.run()) == 14
