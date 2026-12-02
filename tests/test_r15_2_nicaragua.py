"""R15.2: Nicaragua con las fichas técnicas de www.prilabsa.com (oficina en Chinandega).

Fixtures reales en tests/fixtures/prilabsa_ni/, bajados el 2026-12-02: portada,
index.js, el chunk cotizacion.js con el inventario y seis fichas PDF. A cinco se
les quitaron las imágenes con PyMuPDF (el texto extraído quedó idéntico); MPs
(AL017) es el PDF original, un aviso de "documento en proceso de actualización". El catálogo regional es el
fixture de Ecuador (prilabsa_catalogo_p3-23.pdf)."""
import pytest
import requests

import fuentes
import netutil
import powerbi
import schema
from conftest import FIXTURES, ROOT
from paises.ecuador import prilabsa_parser, prilabsa_scraper as catalogo_scraper
from paises.nicaragua import prilabsa, prilabsa_scraper

F = FIXTURES / "prilabsa_ni"
CATALOGO = FIXTURES / "prilabsa_catalogo_p3-23.pdf"
BASE = "https://www.prilabsa.com"
PDF = BASE + "/assets/pdfs/productos/"
FICHAS = {p.name for p in F.glob("*.pdf")}


def _respuesta(url: str, contenido: bytes) -> requests.Response:
    r = requests.Response()
    r.status_code, r.url, r._content = 200, url, contenido
    r.encoding = "utf-8"
    return r


@pytest.fixture
def sitio(tmp_path, monkeypatch):
    """www.prilabsa.com servido desde los fixtures; sólo las fichas con fixture."""
    pedidas = []
    archivos = {BASE + "/": "home.html", BASE + "/assets/index-BpI85POO.js": "index.js",
                BASE + "/assets/cotizacion-C7rYArnW.js": "cotizacion.js"}

    def get(session, url, **kwargs):
        pedidas.append(url)
        nombre = archivos.get(url) or (url.rsplit("/", 1)[1] if url.startswith(PDF) else None)
        if nombre not in set(archivos.values()) | FICHAS:
            raise requests.HTTPError(f"404 {url}")
        return _respuesta(url, (F / nombre).read_bytes())

    monkeypatch.setattr(netutil, "get", get)
    monkeypatch.setattr(prilabsa_scraper, "RAW_DIR", tmp_path / "raw")
    monkeypatch.setattr(catalogo_scraper, "descargar", lambda *a, **k: CATALOGO)
    return pedidas


def test_req1_descubre_las_fichas_de_alimentos_desde_la_portada(sitio):
    inv = prilabsa_scraper.inventario()
    codigos = [p["codigo"] for p in inv]
    assert len(inv) == 23 and codigos[0] == "AL001" and codigos[-1] == "AL024"
    assert "AL010" not in codigos  # EZ Mate: sin ficha PDF en el sitio
    assert all(p["pdf_url"].startswith(PDF) and p["pdf_url"].endswith(".pdf") for p in inv)
    z_pro, = [p for p in inv if p["codigo"] == "AL022"]
    assert z_pro["nombre"] == "Z Pro (Microparticulados)"
    assert z_pro["pdf_url"] == PDF + "AL022_Z_PRO_Microparticulados.pdf"
    assert "Zeigler Bros. Inc." in z_pro["descripcion"]
    # Sin aditivos, equipos ni químicos: sólo la categoría alimentos.
    assert not any(c.startswith(("AD", "EQ", "QU", "PB")) for c in codigos)
    assert sitio[:3] == [BASE + "/", BASE + "/assets/index-BpI85POO.js",
                         BASE + "/assets/cotizacion-C7rYArnW.js"]


def test_req2_fabricante_de_la_ficha_del_sitio_o_del_catalogo_sin_prefijos():
    catalogo = prilabsa_parser.empresas_por_titulo(CATALOGO)
    # (a) la ficha PDF lo nombra
    assert prilabsa.fabricante("SHRIMP MEAL STARTER 55-15\n… de Zeigler Bros. Inc.", "", [], catalogo) == "Zeigler"
    # (b) la descripción del sitio
    assert prilabsa.fabricante("ESPIRULINA REGULAR", "La Espirulina Mackay Marine es …",
                               ["ESPIRULINA REGULAR", "Espirulina"], {}) == "Mackay Marine"
    # (c) catálogo: primer renglón, o los dos primeros juntos
    assert prilabsa.fabricante("ADVANCE FEED", "", ["ADVANCE FEED"], catalogo) == "Mackay Marine"
    assert prilabsa.fabricante("ZM FEED PARA ZOEA / MYSIS", "", ["ZM FEED PARA ZOEA / MYSIS"],
                               catalogo) == "Higashimaru"
    # Sin prefijos: EZ Larva Ultra no es EZ Larva; congelados sin marca
    assert prilabsa.fabricante("EZ LARVA ULTRA", "", ["EZ LARVA ULTRA", "EZ LARVA ULTRA"], catalogo) is None
    assert prilabsa.fabricante("KRILL CONGELADO", "procesado en Canadá", ["KRILL CONGELADO"], catalogo) is None
    # Dos fabricantes distintos en la misma fuente: ambiguo, se pasa a la siguiente
    assert prilabsa.fabricante("Zeigler o Higashimaru", "", ["ADVANCE FEED"], catalogo) == "Mackay Marine"


def test_req3_campos_de_las_fichas_reales_y_avisos(sitio, capsys):
    filas = prilabsa.run()
    por_ficha = {}
    for r in filas:
        por_ficha.setdefault(r["_ficha"], []).append(r)
    assert set(por_ficha) == {"ADVANCE FEED", "ESPIRULINA REGULAR", "SHRIMP MEAL STARTER 55-15",
                              "ZM FEED PARA ZOEA / MYSIS"}

    # Etiquetas a 15 pt de "MICRAS" (el catálogo las tiene a <12 pt)
    shrimp = por_ficha["SHRIMP MEAL STARTER 55-15"]
    assert [r["tamano_pellet_mm"] for r in shrimp] == ["<0.4", "<0.6", "0.6-0.85", "0.85-1.2"]
    assert shrimp[0]["nombre_producto"] == "SHRIMP MEAL STARTER 55-15 <400 micras"
    for r in shrimp:
        assert r["empresa"] == "Zeigler" and r["proteina_pct"] == 55 and r["empaque_kg"] == "16.3,20"
        assert r["fuente_url"] == PDF + "AL021_SHRIMP_MEAL_STARTER_55_15.pdf"
        assert r["etapa_post_larva"] is True

    advance, = por_ficha["ADVANCE FEED"]  # "Proteína Cruda (mínimo)....50%"; la ficha no publica tamaños
    assert advance["empresa"] == "Mackay Marine" and advance["proteina_pct"] == 50
    assert advance["tamano_pellet_mm"] is None
    espirulina, = por_ficha["ESPIRULINA REGULAR"]  # "60-70%" -> vacío (decisión 2026-11-09)
    assert espirulina["empresa"] == "Mackay Marine" and espirulina["proteina_pct"] is None
    assert espirulina["tamano_pellet_mm"] == "0.02"  # "Tamaño promedio de las partículas es de 20μ"
    zm = por_ficha["ZM FEED PARA ZOEA / MYSIS"]
    assert {r["empresa"] for r in zm} == {"Higashimaru"}
    assert all(r["proteina_pct"] is None for r in zm)  # dos dietas con proteína distinta (decisión 2026-11-09)

    aviso = capsys.readouterr().out
    assert "AL024" in aviso and "sin fabricante" in aviso       # EZ Larva Ultra
    assert "AL017" in aviso and "en actualización" in aviso     # MPs: ficha "en proceso de actualizacion"
    for r in filas:
        assert "pais" not in r or r["pais"] is None  # lo agrega el pipeline


def test_req4_nicaragua_registra_prilabsa_y_genera_excel_por_fabricante(sitio, tmp_path):
    assert fuentes.listar(pais="nicaragua") == [("nicaragua", "prilabsa")]
    assert ("nicaragua", "prilabsa") in fuentes.listar(solo_activas=True)
    spec = (ROOT / "ScraperCompetencia.spec").read_text(encoding="utf-8")
    assert "'paises.nicaragua.prilabsa'" in spec and "'paises.nicaragua.prilabsa_scraper'" in spec

    filas = fuentes.run_fuente("nicaragua", "prilabsa")
    assert {r["pais"] for r in filas} == {"nicaragua"}
    import pandas as pd
    master = pd.DataFrame([{k: v for k, v in r.items() if not k.startswith("_")} for r in filas])
    rutas = powerbi.escribir_todo(master, out_dir=tmp_path / "powerbi", human_path=None)
    nombres = sorted(p.name for p in rutas if p.parent.name == "nicaragua")
    assert nombres == ["Higashimaru.xlsx", "Mackay Marine.xlsx", "Zeigler.xlsx"]
    z = pd.read_excel(tmp_path / "powerbi" / "nicaragua" / "Zeigler.xlsx")
    assert z["fuente_url"].str.startswith(PDF).all()


class _SinPalabras:
    """Página sin etiquetas "MICRAS": fuerza los formatos de texto."""
    def extract_words(self):
        return []


@pytest.mark.parametrize("texto,esperado", [
    # Higashimaru (P. VANNAMEI, renglones reales de la ficha AL018)
    ("Z1 ..........................No. 0..........30/50............. 5g × 1-4\n"
     "M1 ........................ No. 1............80/130........... 10g × 1-4\n"
     "PL1 ...................... No. 2............200/300....... 20g × 3-4",
     [("#0 30-50 micras", "0.03-0.05"), ("#1 80-130 micras", "0.08-0.13"), ("#2 200-300 micras", "0.2-0.3")]),
    # Z PRO (AL022)
    ("TAMAÑO DE LAS PARTÍCULA\n150 Micrones...........Mysis 3 a PL 5\n250 Micrones..........PL 5 a PL 8",
     [("150 micras", "0.15"), ("250 micras", "0.25")]),
    # Gold Feed (AL012)
    ("Tamaño de partícula...........................<150, <250 y <350 μm",
     [("<150 micras", "<0.15"), ("<250 micras", "<0.25"), ("<350 micras", "<0.35")]),
    # Pre-Mix PL Raceway (AL019)
    ("ESPECIFICACIONES DEL PRODUCTO\nTamaño de partículas\n0.4 - 0.6 mm, 0.6 - 0.85 mm, 1 mm\n"
     "MiniPellet de 1.5 mm 150.000 partículas/lb",
     [("0.4-0.6 mm", "0.4-0.6"), ("0.6-0.85 mm", "0.6-0.85"), ("1 mm", "1")]),
    # ZM Feed (AL023): la tabla no trae micraje -> sin tamaño
    ("Z1 ..........................No. 0......................... 5g × 1-4", []),
])
def test_req3_formatos_de_tamano_de_las_fichas_sueltas(texto, esperado):
    from paises.nicaragua import prilabsa_parser as fp
    assert fp.tamanos(_SinPalabras(), texto) == esperado


def test_req3_mayor_que_se_publica_tal_cual_con_solo_minimo():
    from paises.nicaragua import prilabsa_parser as fp
    assert fp.tamano(">50") == ">0.05"  # Larva Z-Plus y Larva AP 100 (el catálogo dice "<50")
    assert schema.parse_particula_range(">0.05") == (0.05, None)
    assert schema.parse_particula_range("<0.05") == (None, 0.05)
    assert fp.proteina("Proteína cruda..........................54% (mínima)") == 54  # Cistos
    assert fp.proteina("Proteína Cruda (mínimo).. 50%") == 50  # Gold Feed
