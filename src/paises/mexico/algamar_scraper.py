"""kelproducts-eng.com responde 403 (desafío anti-bot) a clientes sin navegador.
La página se lee con r.jina.ai y la ficha PDF (solo imagen) desde el host de
archivos de Wix, que no tiene el desafío; después, OCR."""
import re

import requests

import netutil
from paises.ecuador.haid_scraper import extract_pdf_text
from paises.mexico.yorba_scraper import HEADERS

PAGINA = "https://www.kelproducts-eng.com/aquacultural"
LECTOR = "https://r.jina.ai/"
# Ficha técnica en español de Algamaron (el resto de los PDF son NBK, Nutrikelp y ABKELP).
FICHA = "26c86c_1cbfe3cd164b456a8203937aa6429dd9.pdf"


def enlace_ficha(html: str) -> str:
    m = re.search(r'https://www\.kelproducts-eng\.com/_files/ugd/' + re.escape(FICHA), html)
    if not m:
        raise ValueError("La página acuícola ya no enlaza la ficha de Algamaron: revisar el folleto nuevo")
    return m[0]


def copia_wix(url: str) -> str:
    archivo = url.rsplit("/", 1)[1]
    return f"https://{archivo.split('_')[0]}.filesusr.com/ugd/{archivo}"


def _get(url, **headers):
    r = netutil.get(requests, url, headers={**HEADERS, **headers}, timeout=90)
    r.raise_for_status()
    return r


def descargar_ficha() -> tuple[str, str]:
    """(URL de la ficha en el sitio, texto OCR)."""
    url = enlace_ficha(_get(LECTOR + PAGINA, **{"X-Return-Format": "html"}).text)
    texto, _ = extract_pdf_text(_get(copia_wix(url)).content)
    return url, texto
