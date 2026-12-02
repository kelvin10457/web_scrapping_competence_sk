"""Epicore (Epicore Ecuador S.A., Guayaquil): portada y fichas PDF de alimento.

Las fichas traen una marca de agua con texto rotado que se intercala letra por
letra en la extracción normal: solo se conservan las líneas horizontales.
"""
import pymupdf
import requests

import netutil
from paises.mexico.yorba_scraper import HEADERS

HOME = "https://www.epicorebionetworks.com/"


def _get(url: str) -> requests.Response:
    r = netutil.get(requests, url, headers=HEADERS, timeout=60)
    r.raise_for_status()
    return r


def fetch(url: str) -> str:
    r = _get(url)
    r.encoding = "utf-8"
    return r.text


def texto_horizontal(pdf_bytes: bytes) -> str:
    lineas = []
    for page in pymupdf.open(stream=pdf_bytes, filetype="pdf"):
        for bloque in page.get_text("dict")["blocks"]:
            for linea in bloque.get("lines", []):
                if abs(linea["dir"][1]) > 0.01:
                    continue  # marca de agua rotada
                texto = " ".join(s["text"] for s in linea["spans"]).strip()
                if texto:
                    lineas.append(texto)
    return "\n".join(lineas)


def fetch_ficha(url: str) -> str:
    return texto_horizontal(_get(url).content)
