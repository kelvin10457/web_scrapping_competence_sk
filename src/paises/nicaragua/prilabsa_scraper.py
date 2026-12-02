"""Prilabsa (www.prilabsa.com), R15.2: inventario de alimentos y fichas PDF.

El sitio es una SPA (verificado 2026-12-02): la portada carga
assets/index-<hash>.js, que carga en diferido assets/cotizacion-<hash>.js con
el inventario de productos embebido ({id:"AL001",...,category:"alimentos",
assets:{pdf:{downloadUrl:"/assets/pdfs/productos/AL001_ADVANCE_FEED.pdf",
exists:!0}}}). Los nombres de los chunks cambian con cada despliegue, por eso se
descubren desde la portada. La API productos.prilabsa.com no trae el PDF."""
from __future__ import annotations

import re
import time
from pathlib import Path
from urllib.parse import unquote

import requests

import netutil

BASE_URL = "https://www.prilabsa.com"
RAW_DIR = netutil.DATA_DIR / "raw" / "prilabsa_ni"
MAX_DIAS_CACHE = 30
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                         "(KHTML, like Gecko) Chrome/130.0 Safari/537.36"}

_INDEX_RE = re.compile(r'src="(/assets/index-[\w-]+\.js)"')
_CHUNK_RE = re.compile(r'assets/cotizacion-[\w-]+\.js')
_REGISTRO_RE = re.compile(r'\{id:"([A-Z]{2}\d+)",')
_STR = r'"((?:[^"\\]|\\.)*)"'
_NOMBRE_RE = re.compile(r'\bname:' + _STR)
_DESCRIPCION_RE = re.compile(r'\bdescription:' + _STR)
_CATEGORIA_RE = re.compile(r'\bcategory:"([^"]*)"')
_PDF_RE = re.compile(r'pdf:\{[^{}]*?downloadUrl:"([^"]+\.pdf)",exists:!0\}')


def _get(url: str, session) -> requests.Response:
    r = netutil.get(session, url, headers=HEADERS, timeout=60)
    r.raise_for_status()
    return r


def _js_str(s: str) -> str:
    return re.sub(r"\\(.)", lambda m: {"n": "\n", "t": "\t"}.get(m.group(1), m.group(1)), s)


def parse_inventario(js: str) -> list[dict]:
    """Registros de la categoría alimentos con ficha PDF publicada."""
    inicios = [m.start() for m in _REGISTRO_RE.finditer(js)] + [len(js)]
    out = []
    for desde, hasta in zip(inicios, inicios[1:]):
        seg = js[desde:hasta]
        cat, pdf, nombre = _CATEGORIA_RE.search(seg), _PDF_RE.search(seg), _NOMBRE_RE.search(seg)
        if not (cat and cat.group(1) == "alimentos" and pdf and nombre):
            continue
        desc = _DESCRIPCION_RE.search(seg)
        out.append({"codigo": _REGISTRO_RE.match(seg).group(1), "nombre": _js_str(nombre.group(1)),
                     "descripcion": _js_str(desc.group(1)) if desc else "",
                     "pdf_url": BASE_URL + pdf.group(1)})
    return out


def inventario(session=None) -> list[dict]:
    s = session or requests.Session()
    home = _get(BASE_URL + "/", s).text
    m = _INDEX_RE.search(home)
    if not m:
        raise ValueError("Prilabsa: la portada no enlaza assets/index-*.js")
    index_js = _get(BASE_URL + m.group(1), s).text
    m = _CHUNK_RE.search(index_js)
    if not m:
        raise ValueError("Prilabsa: index.js no carga el chunk cotizacion-*.js")
    return parse_inventario(_get(f"{BASE_URL}/{m.group(0)}", s).text)


def descargar_ficha(url: str, session=None, max_dias: int = MAX_DIAS_CACHE) -> Path:
    destino = RAW_DIR / unquote(url.rsplit("/", 1)[1])
    if destino.exists() and time.time() - destino.stat().st_mtime < max_dias * 86400:
        return destino
    r = _get(url, session or requests.Session())
    if not r.content.startswith(b"%PDF"):
        raise ValueError(f"Prilabsa: {url} no es un PDF")
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(r.content)
    return destino
