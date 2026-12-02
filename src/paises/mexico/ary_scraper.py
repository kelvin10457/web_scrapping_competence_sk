"""Páginas de cultivo de ARY Agroindustrial y sus fichas PDF.

Los enlaces permanentes (/cultivo-intensivo/) dan 404 porque el .htaccess del
sitio está roto; WordPress sigue respondiendo con su consulta nativa ?pagename=.
"""
import requests

import netutil
from paises.ecuador.haid_scraper import extract_pdf_text
from paises.mexico.yorba_scraper import HEADERS

BASE = "https://aryagroindustrial.com/"
SLUGS = ("cultivo-semi-intensivo", "cultivo-intensivo")


def url(slug: str) -> str:
    return f"{BASE}?pagename={slug}"


def fetch(page_url: str) -> str:
    r = netutil.get(requests, page_url, headers=HEADERS, timeout=30)
    r.raise_for_status()
    r.encoding = "utf-8"
    return r.text


def fetch_ficha(pdf_url: str) -> str:
    r = netutil.get(requests, pdf_url, headers=HEADERS, timeout=60)
    r.raise_for_status()
    return extract_pdf_text(r.content)[0]
