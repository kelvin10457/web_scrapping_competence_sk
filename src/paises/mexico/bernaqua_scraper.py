"""Categoría Bernaqua y anexos de las fichas mexicanas de Acuacultura."""
from urllib.parse import urlsplit

import requests
from bs4 import BeautifulSoup

import netutil
from paises.ecuador.haid_scraper import extract_pdf_text
from paises.mexico.apiaba_scraper import BASE_URL, HEADERS, discover_product_urls, fetch

LISTING_URL = BASE_URL + "/productos-marcas/bernaqua/"


def descargar(url, session):
    response = netutil.get(session, url, headers=HEADERS, timeout=30)
    response.raise_for_status()
    return response.content


def leer_pdf(url, session):
    return extract_pdf_text(descargar(url, session))[0]


def _anexo_local(url):
    partes = urlsplit(url)
    if partes.netloc == urlsplit(BASE_URL).netloc and partes.path.startswith("/wp-content/uploads/"):
        return BASE_URL + partes.path
    return None


def scrape_all():
    with requests.Session() as session:
        for url in discover_product_urls(fetch(LISTING_URL, session=session)):
            html = fetch(url, session=session)
            cabecera = BeautifulSoup(html, "lxml").select_one(".who-pattern-product-leading")
            item = {"url": url, "html": html}
            if cabecera:
                pdf = cabecera.select_one('a[href$=".pdf"]')
                titulo = cabecera.find("h1")
                nombre = titulo.get_text(strip=True).rstrip("®").casefold() if titulo else ""
                # No atribuir a Artemia Cysts el anexo copiado de BioSpheres.
                if pdf and nombre != "artemia cysts" and (enlace := _anexo_local(pdf["href"])):
                    item["pdf"] = leer_pdf(enlace, session)
                if nombre == "mem nature":
                    img = cabecera.select_one("img[src]")
                    if img and (enlace := _anexo_local(img["src"])):
                        item["etiqueta"] = descargar(enlace, session)
            yield item
