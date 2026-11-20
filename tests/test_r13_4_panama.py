"""R13.4 — Panamá: surtido Zeigler vía Prilabsa Panamá, Excelente Camarón (Avícola Grecia) y MIDA RA-2447-23.

Investigación. Fixtures: descargados LIVE el 2026-11-20 de fuentes públicas (mida.gob.pa, prilabsa.com).
Los tests parsean los fixtures reales; sin red al correr pytest.
"""
import pdfplumber

import registros_oficiales as ro
from conftest import FIXTURES

PAN = FIXTURES / "panama"
CAT_OCT = PAN / "CATALOGO_PRODUCTOS_OCTUBRE_PRILABSA_2025.pdf"
NAC_LIVE = PAN / "Alimentos-nacionales-vigentes-2026-1_live.pdf"
NAC_FIX = FIXTURES / "mida" / "Alimentos-nacionales-vigentes-2026-1.pdf"
PGA_LIVE = PAN / "Alimentos-registrados-en-PGA_v2026-01.pdf"
PGA_FIX = FIXTURES / "mida" / "Alimentos-registrados-en-PGA.pdf"


def _text(path):
    with pdfplumber.open(path) as f:
        return "\n".join((p.extract_text() or "") for p in f.pages)


def test_req1_surtido_zeigler_via_prilabsa_panama():
    cat = _text(CAT_OCT)
    # Presencia de Prilabsa en Panamark Free Zone (Vía Panamericana, Corregimiento Pacora, Galeras 11 y 12).
    assert "CIUDAD DE PANAMÁ" in cat
    assert "Panapark Free" in cat
    assert "PACORA" in cat
    assert "Galera 11 y 12" in cat
    assert "636 01820" in cat
    # Productos de Zeigler listados en el catálogo (Prilabsa distribuidor de Zeigler Bros. Inc.).
    assert "LARVA Z - PLUS (Microparticulados)" in cat
    assert "LARVA AP 100 (Microparticulados)" in cat
    assert "EZ LARVA (Microencapsulados)" in cat
    assert "SHRIMP MEAL" in cat
    assert "STARTER 55-15" in cat
    assert "PRE-MIX SHRIMP PL" in cat


def test_req2_ra_2447_23_excellent_camaron_verificado():
    assert NAC_LIVE.read_bytes() == NAC_FIX.read_bytes()  # PDF vivo idéntico al PDF de R8.9
    assert PGA_LIVE.read_bytes() == PGA_FIX.read_bytes()
    r = {row["registro"]: row for row in ro.parse_mida_nacional(NAC_LIVE)}["RA-2447-23"]
    assert r["nombre_producto"] == "EXCELLENT CAMARÓN"
    assert r["clasificacion"] == "ALIMENTO BALANCEADO"
    assert r["empresa_registro"] == "AVÍCOLA GRECIA, S.A."
    assert r["vigencia"] == "2028-04-10"


def test_req3_ficha_oferta_de_excelente_camaron_no_publicada():
    # Oferta/ficha comercial de Excelente Camarón: no aparece en el catálogo de Prilabsa ni en el PGA vivo.
    assert "excelente camarón" not in _text(CAT_OCT).lower()
    assert "excelente camarón" not in _text(PGA_LIVE).lower()
