"""Catálogo PDF 2024 de Acuaequipos (46 MB): se descarga entero y se lee por página."""
import pymupdf
import requests

import netutil
from paises.mexico.yorba_scraper import HEADERS

URL = "https://acuaequipos.mx/catalogos/Catalogo_66eb401750328_18092024.pdf"


def descargar(url: str) -> bytes:
    r = netutil.get(requests, url, headers=HEADERS, timeout=120)
    r.raise_for_status()
    return r.content


def paginas(pdf: bytes) -> list[tuple[int, str]]:
    """(número de página 1-based, texto) de cada página."""
    with pymupdf.open(stream=pdf, filetype="pdf") as doc:
        return [(i + 1, page.get_text()) for i, page in enumerate(doc)]
