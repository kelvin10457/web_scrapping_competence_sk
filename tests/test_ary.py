"""R17.1: ARY Agroindustrial (México), páginas de cultivo vía /?pagename= y fichas PDF."""
from datetime import date

import pytest

from conftest import FIXTURES
from paises.ecuador.haid_scraper import extract_pdf_text
from paises.mexico import ary_parser as parser
from paises.mexico import ary_scraper as scraper

DIR = FIXTURES / "ary_mx"
BASE = "https://aryagroindustrial.com/wp-content/uploads/2019/06/"
PDFS = ["Certificado_y_Especificaciones_Ary_Total_Nutrition_40_9_Starter.pdf",
        "Certificado_y_Especificaciones_Ary_Total_Nutrition_35_8_Micropellet_2_MM.pdf",
        "Certificado_y_Especificaciones_Ary_Total_Nutrition_35_7_Pellet_2.4_MM.pdf"]
FICHAS = {BASE + n: extract_pdf_text((DIR / n).read_bytes())[0] for n in PDFS}
PAGINAS = {slug: (DIR / f"{slug}.html").read_text(encoding="utf-8") for slug in scraper.SLUGS}


def _rows():
    rows = []
    for slug, html in PAGINAS.items():
        rows += parser.parse_page(scraper.url(slug), html, FICHAS)
    return {r["nombre_producto"]: r for r in rows}


# REQ-1
def test_req1_urls_fichas_y_error_sin_pestanas():
    assert scraper.url("cultivo-intensivo") == "https://aryagroindustrial.com/?pagename=cultivo-intensivo"
    assert set(parser.enlaces_fichas(PAGINAS["cultivo-semi-intensivo"])) == set(FICHAS)
    with pytest.raises(ValueError, match="pestañas"):
        parser.parse_page(scraper.url("cultivo-intensivo"), "<html><body>404</body></html>", {})


# REQ-2
def test_req2_una_fila_por_pestana():
    rows = _rows()
    assert len(rows) == 11
    semi = {n: r["proteina_pct"] for n, r in rows.items() if n.endswith("semi intensivo")}
    assert semi == {f"Camarón {p} Cultivo semi intensivo": float(p.split("/")[0])
                    for p in ("40/9", "35/8", "35/7", "30/7", "28/7", "25/7")}
    inten = sorted(n for n in rows if n.endswith(" Cultivo intensivo"))
    assert inten == sorted(f"Camarón {p} Cultivo intensivo" for p in ("35/8", "35/7", "30/7", "28/7", "25/7"))
    assert rows["Camarón 28/7 Cultivo intensivo"]["proteina_pct"] == 28


# REQ-3
def test_req3_ficha_solo_si_coincide():
    rows = _rows()
    s = " Cultivo semi intensivo"
    assert (rows["Camarón 40/9" + s]["tamano_pellet_mm"], rows["Camarón 40/9" + s]["tipo_presentacion"]) == ("1.8", None)
    assert (rows["Camarón 35/8" + s]["tamano_pellet_mm"], rows["Camarón 35/8" + s]["tipo_presentacion"]) == ("2", "Micropellet")
    assert (rows["Camarón 35/7" + s]["tamano_pellet_mm"], rows["Camarón 35/7" + s]["tipo_presentacion"]) == ("2.4", "Pellet")
    # 30/7 (semi) y todas las de intensivo enlazan la ficha del 40/9: no se usa.
    for n in ("Camarón 30/7" + s, "Camarón 35/8 Cultivo intensivo", "Camarón 25/7 Cultivo intensivo"):
        assert rows[n]["tamano_pellet_mm"] is None and rows[n]["tipo_presentacion"] is None
    assert not any(r.get("_conflictos") for r in rows.values())


def test_req3_proteina_distinta_va_a_conflictos():
    fichas = {u: t.replace("MÍNIMO 35.0%", "MÍNIMO 36.0%") for u, t in FICHAS.items()}
    rows = {r["nombre_producto"]: r for r in parser.parse_page(
        scraper.url("cultivo-semi-intensivo"), PAGINAS["cultivo-semi-intensivo"], fichas)}
    r = rows["Camarón 35/7 Cultivo semi intensivo"]
    assert r["proteina_pct"] == 35
    assert r["_conflictos"][0]["campo"] == "proteina_pct"


# REQ-4
def test_req4_campos_fijos_y_registro(monkeypatch):
    for nombre, r in _rows().items():
        assert r["empresa"] == "ARY Agroindustrial"
        assert r["empaque_kg"] == 25
        assert r["fuente_url"].startswith("https://aryagroindustrial.com/?pagename=cultivo-")
        assert r["fecha_extraccion"] == date.today().isoformat()
        assert all(v is None for k, v in r.items() if k.startswith("etapa_"))
        assert r["_etapas_detectadas"] is True
    import fuentes
    from paises.mexico import ary
    assert ("mexico", "ary") in fuentes.listar()
    monkeypatch.setattr(scraper, "fetch", lambda url: PAGINAS[url.rsplit("=", 1)[1]])
    monkeypatch.setattr(scraper, "fetch_ficha", lambda url: FICHAS.get(url, ""))
    assert len(ary.run()) == 11
