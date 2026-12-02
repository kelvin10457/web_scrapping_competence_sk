"""R17.2: ARECA (Honduras), páginas de línea con análisis en imagen + distribuidora en Choluteca."""
from datetime import date
from functools import lru_cache

import pytest

from conftest import FIXTURES
from paises.honduras import areca_parser as parser
from paises.honduras import areca_scraper as scraper

DIR = FIXTURES / "areca_hn"
HOME = (DIR / "home.html").read_text(encoding="utf-8")
CATALOGO = (DIR / "camaron.html").read_text(encoding="utf-8")
PELET = parser.lineas_peletizadas(CATALOGO)
PAGINAS = {slug: (DIR / f"{slug}.html").read_text(encoding="utf-8") for slug in scraper.SLUGS}


@lru_cache
def _ocr(slug):
    """{url: texto OCR} de las imágenes de tabla que enlaza la página (fixture real)."""
    return {u: scraper.ocr_png((DIR / "img" / u.rsplit("/", 1)[1]).read_bytes())
            for u in parser.imagenes_tabla(PAGINAS[slug])}


def _rows():
    rows = []
    for slug in scraper.SLUGS:
        rows += parser.parse_page(scraper.url(slug), PAGINAS[slug], _ocr(slug), PELET)
    return {r["nombre_producto"]: r for r in rows}


# REQ-1
def test_req1_distribuidora_honduras_y_ocr():
    parser.verificar_distribuidora(HOME)
    with pytest.raises(ValueError, match="Honduras"):
        parser.verificar_distribuidora(HOME.replace("ARECA Honduras", "ARECA"))
    textos = _ocr("camaronsht")
    assert len(textos) == 7
    assert sum("cruda m" in t for t in textos.values()) == 6


# REQ-2
def test_req2_doce_filas_en_orden():
    rows = _rows()
    esperado = {f"Camarón{l} {p}%" for l in ("", " SHT") for p in (25, 28, 30, 32, 35, 40)}
    assert set(rows) == esperado
    ocr = dict(list(_ocr("camaronsht").items())[1:])  # sin la tabla de alimentación: falta una ficha
    ocr.popitem()
    with pytest.raises(ValueError, match="fichas"):
        parser.parse_page(scraper.url("camaronsht"), PAGINAS["camaronsht"], ocr, PELET)


# REQ-3
def test_req3_proteina_de_la_ficha_y_conflicto():
    rows = _rows()
    for nombre, r in rows.items():
        assert r["proteina_pct"] == float(nombre.split()[-1].rstrip("%"))
        assert not r.get("_conflictos")
    ocr = {u: t.replace("mínima 28%", "mínima 29%") for u, t in _ocr("producto-camaron-cht").items()}
    r = {x["nombre_producto"]: x for x in parser.parse_page(
        scraper.url("producto-camaron-cht"), PAGINAS["producto-camaron-cht"], ocr, PELET)}["Camarón 28%"]
    assert r["proteina_pct"] == 28 and r["_conflictos"][0]["campo"] == "proteina_pct"
    sin_valor = {u: t.replace("mínima 32%", "mínima") for u, t in _ocr("producto-camaron-cht").items()}
    r = {x["nombre_producto"]: x for x in parser.parse_page(
        scraper.url("producto-camaron-cht"), PAGINAS["producto-camaron-cht"], sin_valor, PELET)}["Camarón 32%"]
    assert r["proteina_pct"] == 32 and not r.get("_conflictos")


# REQ-4
def test_req4_campos_y_registro(monkeypatch):
    assert PELET == {"SHT", "IM", "PLUS", "PREMIUM"}
    sht = parser.parse_page(scraper.url("camaronsht"), PAGINAS["camaronsht"], _ocr("camaronsht"), set())
    assert {r["tipo_presentacion"] for r in sht} == {None}
    for r in _rows().values():
        assert (r["empresa"], r["tipo_presentacion"]) == ("ARECA", "Pellet")
        assert r["tamano_pellet_mm"] is None and r["empaque_kg"] is None
        assert all(v is None for k, v in r.items() if k.startswith("etapa_"))
        assert r["_etapas_detectadas"] is True
        assert r["fuente_url"] in {scraper.url(s) for s in scraper.SLUGS}
        assert r["fecha_extraccion"] == date.today().isoformat()
    import fuentes
    from paises.honduras import areca
    assert ("honduras", "areca") in fuentes.listar()
    paginas = {scraper.HOME: HOME, scraper.CATALOGO: CATALOGO, **{scraper.url(s): PAGINAS[s] for s in scraper.SLUGS}}
    monkeypatch.setattr(scraper, "fetch", lambda url: paginas[url])
    textos = {**_ocr("producto-camaron-cht"), **_ocr("camaronsht")}
    monkeypatch.setattr(scraper, "fetch_ocr", lambda url: textos[url])
    assert len(areca.run()) == 12
