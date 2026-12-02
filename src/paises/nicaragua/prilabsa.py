"""Prilabsa Nicaragua (oficina y bodega en Chinandega), R15.2: fichas técnicas
de www.prilabsa.com. Decisión del usuario 2026-12-02: basta como evidencia de
oferta si la dieta tiene ficha PDF. Empresa = fabricante (como Ecuador, R7.7)."""
from __future__ import annotations

import datetime
import re

import pdfplumber
import requests

import netutil
from paises.ecuador import prilabsa_parser, prilabsa_scraper as catalogo_scraper
from paises.nicaragua import prilabsa_parser as ficha_parser, prilabsa_scraper

FABRICANTES = prilabsa_parser.FABRICANTES  # {"ZEIGLER": "Zeigler", ...}
# MPs (2026-12-02): "Ficha Tecnica del Producto / Documento en proceso de actualizacion".
_EN_ACTUALIZACION_RE = re.compile(r"en proceso de actualizaci", re.I)


def _unico(texto: str) -> str | None:
    """El fabricante que nombra el texto, si nombra uno solo."""
    hallados = {v for k, v in FABRICANTES.items() if k in (texto or "").upper()}
    return hallados.pop() if len(hallados) == 1 else None


def fabricante(texto_pdf: str, descripcion: str, nombres: list[str], catalogo: dict[str, str]) -> str | None:
    """(a) ficha PDF -> (b) descripción del sitio -> (c) catálogo regional por
    coincidencia exacta del nombre (sin prefijos). None si ninguna lo dice."""
    for texto in (texto_pdf, descripcion):
        if empresa := _unico(texto):
            return empresa
    for nombre in nombres:
        if empresa := catalogo.get(prilabsa_parser.clave_titulo(nombre)):
            return empresa
    return None


def run(session=None) -> list[dict]:
    hoy = datetime.date.today().isoformat()
    catalogo = prilabsa_parser.empresas_por_titulo(catalogo_scraper.descargar(session=session))
    records = []
    for prod in prilabsa_scraper.inventario(session):
        etiqueta = f"{prod['codigo']} {prod['nombre']}"
        try:
            path = prilabsa_scraper.descargar_ficha(prod["pdf_url"], session)
        except (requests.RequestException, netutil.BlockedError, ValueError) as e:
            print(f"  [aviso] Prilabsa {etiqueta}: no se pudo bajar la ficha ({e}); queda fuera.")
            continue
        with pdfplumber.open(path) as pdf:
            page = pdf.pages[0]
            texto = "\n".join(p.extract_text() or "" for p in pdf.pages)
            renglones = prilabsa_parser.lineas(texto)
            if not renglones or _EN_ACTUALIZACION_RE.search(texto):
                print(f"  [aviso] Prilabsa {etiqueta}: ficha sin texto o en actualización; queda fuera.")
                continue
            empresa = fabricante(texto, prod["descripcion"], [renglones[0], prod["nombre"]], catalogo)
            if empresa is None:
                print(f"  [aviso] Prilabsa {etiqueta}: sin fabricante en la ficha, el sitio ni el catálogo; queda fuera.")
                continue
            records.extend(ficha_parser.registros(page, texto, empresa, prod["pdf_url"], hoy))
    return records
