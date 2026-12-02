"""ARECA (Vitali Alimentos): portada con centros de distribución y páginas de línea de camarón.

El análisis garantizado de cada dieta es un PNG con fondo transparente: se compone
sobre blanco antes del OCR (si no, Tesseract solo ve el encabezado rojo).
"""
import io

import pytesseract
import requests
from PIL import Image

import netutil
import ocr
from paises.mexico.yorba_scraper import HEADERS

HOME = "https://areca.com.gt/"
CATALOGO = "https://www.areca.com.gt/camaron/"
SLUGS = ("producto-camaron-cht", "camaronsht")


def url(slug: str) -> str:
    return f"https://www.areca.com.gt/{slug}/"


def _get(u: str) -> requests.Response:
    r = netutil.get(requests, u, headers=HEADERS, timeout=40)
    r.raise_for_status()
    return r


def fetch(u: str) -> str:
    r = _get(u)
    r.encoding = "utf-8"
    return r.text


def ocr_png(data: bytes) -> str:
    ocr.configurar()
    im = Image.open(io.BytesIO(data)).convert("RGBA")
    plano = Image.alpha_composite(Image.new("RGBA", im.size, "white"), im).convert("RGB")
    return pytesseract.image_to_string(plano, lang="spa", config="--psm 6")


def fetch_ocr(u: str) -> str:
    return ocr_png(_get(u).content)
