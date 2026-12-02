"""R16.4: AlgaMar (Kelproducts, México), ficha técnica de Algamaron."""
from datetime import date

import pytest

from conftest import FIXTURES
from paises.mexico import algamar_parser as parser, algamar_scraper as scraper

FIX = FIXTURES / "algamar_mx"
PAGINA = (FIX / "aquacultural_jina.html").read_text(encoding="utf-8")
OCR = (FIX / "ficha_algamaron_ocr.txt").read_text(encoding="utf-8")
URL = "https://www.kelproducts-eng.com/_files/ugd/26c86c_1cbfe3cd164b456a8203937aa6429dd9.pdf"


def _rows():
    return {r["nombre_producto"]: r for r in parser.parse_ficha(URL, OCR)}


# REQ-1
def test_req1_la_pagina_enlaza_la_ficha_y_falla_si_no():
    assert scraper.enlace_ficha(PAGINA) == URL
    assert scraper.copia_wix(URL) == "https://26c86c.filesusr.com/ugd/26c86c_1cbfe3cd164b456a8203937aa6429dd9.pdf"
    with pytest.raises(ValueError, match="ficha"):
        scraper.enlace_ficha(PAGINA.replace("1cbfe3cd164b456a8203937aa6429dd9", "otra"))


# REQ-2
def test_req2_dos_filas_solo_si_es_la_ficha_de_algamaron():
    assert list(_rows()) == ["Algamaron Micropellet 30/35", "Algamaron Pellet 30/35"]
    assert parser.parse_ficha(URL, "NBK® Natural Kelp Binder para camarón") == []


# REQ-3
def test_req3_campos_de_la_tabla():
    rows = _rows()
    assert [(r["tamano_pellet_mm"], r["empaque_kg"]) for r in rows.values()] == [("2", "25"), ("2.4", "25")]
    for r in rows.values():
        assert r["tipo_presentacion"] == "Extruido"
        assert r["proteina_pct"] is None
        assert all(v is None for k, v in r.items() if k.startswith("etapa_"))
        assert r["_etapas_detectadas"] is True


# REQ-4
def test_req4_empresa_url_y_run(monkeypatch):
    import fuentes
    from paises.mexico import algamar
    for r in _rows().values():
        assert (r["empresa"], r["fuente_url"]) == ("AlgaMar", URL)
        assert r["fecha_extraccion"] == date.today().isoformat()
    assert ("mexico", "algamar") in fuentes.listar()
    monkeypatch.setattr(scraper, "descargar_ficha", lambda: (URL, OCR))
    assert len(algamar.run()) == 2
