"""R12.2: la ficha comercial de MateMAX y el titular registrado en Panamá."""
import requests

import fuentes
import netutil
import registros_oficiales
import schema
from conftest import FIXTURES
from paises.panama import farallon_parser

URL = "https://seatechpanama.com/matemax/"
HTML = (FIXTURES / "seatech_matemax.html").read_text(encoding="utf-8")


def test_req1_identidad_contra_pga():
    r, = farallon_parser.parse_page(URL, HTML)
    pga = registros_oficiales.parse_mida_pga(FIXTURES / "mida/Alimentos-registrados-en-PGA.pdf")
    registro, = [f for f in pga if f["registro"] == "RA-2550-25"]
    assert r["nombre_producto"] == "MateMAX"
    assert r["nombre_producto"].upper() == registro["nombre_producto"]
    assert r["empresa"] == "Farallon Aquaculture"
    assert r["empresa"].upper() == registro["empresa_registro"].rstrip(",")
    assert registro["vigencia"] == "2030-12-09" and r["fuente_url"] == URL
    assert farallon_parser.parse_page(URL, HTML.replace("Matemax", "Otro")) == []


def test_req2_tecnologia_etapa_y_campos_no_publicados():
    r, = farallon_parser.parse_page(URL, HTML)
    assert r["tipo_presentacion"] == "Extruido"
    assert r["etapa_reproductores"] is True
    assert all(r[c] is False for c in schema.ETAPA_COLUMNS if c != "etapa_reproductores")
    assert all(r[c] is None for c in ("proteina_pct", "tamano_pellet_mm",
                                       "particula_min_mm", "particula_max_mm"))


def test_req3_empaques_no_multiplican_sku():
    r, = farallon_parser.parse_page(URL, HTML)
    assert r["empaque_kg"] == "1,2,10"


def test_req4_fuente_activa_y_empaquetada(monkeypatch):
    def get(session, url, **kwargs):
        assert url == URL
        response = requests.Response()
        response.status_code, response.encoding, response._content = 200, "utf-8", HTML.encode()
        return response

    monkeypatch.setattr(netutil, "get", get)
    assert fuentes.listar(empresa="farallon", solo_activas=True) == [("panama", "farallon")]
    r, = fuentes.run_fuente("panama", "farallon")
    assert r["pais"] == "panama" and r["nombre_producto"] == "MateMAX"
    spec = (FIXTURES.parents[1] / "ScraperCompetencia.spec").read_text(encoding="utf-8")
    for sufijo in ("", "_parser", "_scraper"):
        assert f"'paises.panama.farallon{sufijo}'" in spec
