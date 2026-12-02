"""R16.3: Mega-Supply en México vía el catálogo PDF 2024 de Acuaequipos."""
from datetime import date

from conftest import FIXTURES
from paises.mexico import megasupply_parser as parser, megasupply_scraper as scraper

URL = "https://acuaequipos.mx/catalogos/Catalogo_66eb401750328_18092024.pdf"
PDF = (FIXTURES / "megasupply_mx" / "catalogo_2024_p18-24.pdf").read_bytes()
SPHE = ["75-100", "100-150", "150-250", "250-350", "350-500", "500-800"]


def _paginas():
    # El fixture empieza en la página 18 del PDF completo.
    return [(n + 17, t) for n, t in scraper.paginas(PDF)]


def _rows():
    return {r["nombre_producto"]: r for r in parser.parse_catalogo(URL, _paginas())}


def _etapas(r):
    return {k[len("etapa_"):] for k, v in r.items() if k.startswith("etapa_") and v}


# REQ-1
def test_req1_once_filas_por_contenido():
    nombres = list(_rows())
    assert nombres == [f"MegaSphe {t} µm" for t in SPHE] + [
        "MegaFlake", "MEGATURE-M", "MegaLikuid A", "MegaLikuid B", "MegaLikuid C"]
    # El orden de las páginas no importa: se reconocen por su texto.
    assert len(parser.parse_catalogo(URL, list(reversed(_paginas())))) == 11


# REQ-2
def test_req2_proteina():
    rows = _rows()
    assert {rows[f"MegaSphe {t} µm"]["proteina_pct"] for t in SPHE} == {55}
    assert [rows[n]["proteina_pct"] for n in ("MegaFlake", "MEGATURE-M", "MegaLikuid A",
                                              "MegaLikuid B", "MegaLikuid C")] == [45, 45, 6.5, 6.5, 8.5]


# REQ-3
def test_req3_tamano_y_empaque():
    rows = _rows()
    assert [rows[f"MegaSphe {t} µm"]["tamano_pellet_mm"] for t in SPHE] == [
        "0.075-0.1", "0.1-0.15", "0.15-0.25", "0.25-0.35", "0.35-0.5", "0.5-0.8"]
    assert [rows[f"MegaSphe {t} µm"]["empaque_kg"] for t in SPHE] == [
        "1", "1", "3", "3,10,12,20", "10,12,20", "10,12,20"]
    assert [rows[f"MegaLikuid {x}"]["tamano_pellet_mm"] for x in "ABC"] == ["0.005-0.05", "0.05-0.12", "0.12-0.4"]
    assert [rows[f"MegaLikuid {x}"]["empaque_kg"] for x in "ABC"] == [None, None, None]
    assert (rows["MegaFlake"]["empaque_kg"], rows["MegaFlake"]["tamano_pellet_mm"]) == ("5,7,9,10", None)
    assert (rows["MEGATURE-M"]["empaque_kg"], rows["MEGATURE-M"]["tamano_pellet_mm"]) == ("10,20", None)


# REQ-4
def test_req4_tipo_etapas_empresa_url():
    rows = _rows()
    assert rows["MegaSphe 75-100 µm"]["tipo_presentacion"] == "Microextruido"
    assert rows["MegaFlake"]["tipo_presentacion"] == "Hojuela"
    assert rows["MEGATURE-M"]["tipo_presentacion"] == "Pellet"
    assert rows["MegaLikuid C"]["tipo_presentacion"] == "Líquido"
    assert _etapas(rows["MegaSphe 500-800 µm"]) == {"larva", "post_larva", "precria"}
    assert _etapas(rows["MegaFlake"]) == {"larva", "post_larva"}
    assert _etapas(rows["MEGATURE-M"]) == {"reproductores"}
    assert _etapas(rows["MegaLikuid B"]) == {"larva", "post_larva"}
    assert rows["MegaSphe 75-100 µm"]["fuente_url"] == URL + "#page=18"
    assert rows["MegaFlake"]["fuente_url"] == URL + "#page=20"
    assert rows["MegaLikuid C"]["fuente_url"] == URL + "#page=24"
    for r in rows.values():
        assert r["empresa"] == "Megasupply"
        assert r["fecha_extraccion"] == date.today().isoformat()
        assert r["_etapas_detectadas"] is True


# REQ-5
def test_req5_registrado_y_run(monkeypatch):
    import fuentes
    from paises.mexico import megasupply
    assert ("mexico", "megasupply") in fuentes.listar()
    monkeypatch.setattr(scraper, "descargar", lambda url: PDF)
    assert len(megasupply.run()) == 11
