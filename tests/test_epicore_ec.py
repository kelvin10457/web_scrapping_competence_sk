"""R17.5: Epicore (Ecuador), oficina en Guayaquil + fichas PDF con registro sanitario ecuatoriano."""
from datetime import date

import pytest

from conftest import FIXTURES
from paises.ecuador import epicore_parser as parser
from paises.ecuador import epicore_scraper as scraper

DIR = FIXTURES / "epicore_ec"
HOME = (DIR / "home.html").read_text(encoding="utf-8")
TEXTOS = {u: scraper.texto_horizontal((DIR / u.rsplit("/", 1)[1]).read_bytes())
          for u in parser.fichas_alimento(HOME)}


def _rows():
    rows = []
    for url, texto in TEXTOS.items():
        rows += parser.parse_ficha(url, texto)
    return {r["nombre_producto"]: r for r in rows}


# REQ-1
def test_req1_oficina_ecuador_y_fichas_de_alimento():
    parser.verificar_oficina(HOME)
    with pytest.raises(ValueError, match="Ecuador"):
        parser.verificar_oficina(HOME.replace("Epicore Ecuador S.A.", "Epicore S.A."))
    assert sorted(u.rsplit("/", 1)[1] for u in TEXTOS) == [
        "EPI-ALGAE.pdf", "EPIBAL-O.pdf", "EPICAP-O.pdf", "EPIFEED-AR1.pdf", "EPIFEED-LHF.pdf"]
    ar1 = next(t for u, t in TEXTOS.items() if u.endswith("AR1.pdf"))
    assert "Proteína mín. 10%" in ar1  # sin la marca de agua rotada intercalada


# REQ-2
def test_req2_una_fila_por_variante_y_tamano():
    rows = _rows()
    assert {n: r["tamano_pellet_mm"] for n, r in rows.items()} == {
        "Epifeed AR1": "0.05-0.125",
        "Epifeed LHF1": "0.03", "Epifeed LHF2": "0.085",
        "Epicap O 5-50 µm": "0.005-0.05", "Epicap O 50-100 µm": "0.05-0.1",
        "Epicap O 100-200 µm": "0.1-0.2", "Epicap O 200-300 µm": "0.2-0.3",
        "Epibal O 300": "0.3", "Epibal O 500": "0.5", "Epibal O 700": "0.7", "Epibal O 1000": "1",
        "Epi-Algae": None,
    }


# REQ-3
def test_req3_proteina_garantizada_y_conflictos():
    rows = _rows()
    prot = {n: r["proteina_pct"] for n, r in rows.items()}
    assert prot["Epifeed AR1"] == 10 and prot["Epifeed LHF1"] == prot["Epifeed LHF2"] == 11
    assert prot["Epicap O 5-50 µm"] == 57 and prot["Epibal O 700"] == 56 and prot["Epi-Algae"] == 3
    conf = {n: r["_conflictos"][0]["candidatos"] for n, r in rows.items() if r.get("_conflictos")}
    assert set(conf) == {"Epifeed AR1", "Epifeed LHF1", "Epifeed LHF2", "Epi-Algae"}
    assert conf["Epifeed LHF2"] == "11 (garantizado) | 15 (composicion)"
    assert conf["Epi-Algae"] == "3 (garantizado) | 3.7 (composicion)"


# REQ-4
def test_req4_presentacion_etapas_empaque_y_registro(monkeypatch):
    rows = _rows()
    pres = {n.split()[0]: r["tipo_presentacion"] for n, r in rows.items()}
    assert pres == {"Epifeed": "Líquido", "Epicap": "Microencapsulado", "Epibal": "Microextruido",
                    "Epi-Algae": "Líquido"}
    assert rows["Epifeed LHF1"]["etapa_larva"] is True and rows["Epifeed LHF1"]["etapa_post_larva"] is False
    assert rows["Epibal O 300"]["etapa_post_larva"] is True and rows["Epibal O 300"]["etapa_larva"] is False
    assert all(v is None for k, v in rows["Epi-Algae"].items() if k.startswith("etapa_"))
    assert {n: r["empaque_kg"] for n, r in rows.items() if r["empaque_kg"] is not None} == {
        "Epifeed AR1": 1, "Epifeed LHF1": 1, "Epifeed LHF2": 1,
        **{f"Epibal O {t}": 20 for t in (300, 500, 700, 1000)}}
    for r in rows.values():
        assert r["empresa"] == "Epicore" and r["_etapas_detectadas"] is True
        assert r["fuente_url"].startswith("https://www.epicorebionetworks.com/wp-content/uploads/")
        assert r["fecha_extraccion"] == date.today().isoformat()
    import fuentes
    from paises.ecuador import epicore
    assert ("ecuador", "epicore") in fuentes.listar()
    monkeypatch.setattr(scraper, "fetch", lambda url: HOME)
    monkeypatch.setattr(scraper, "fetch_ficha", lambda url: TEXTOS[url])
    assert len(epicore.run()) == 12
