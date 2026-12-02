"""Páginas de línea de ARECA: títulos «CAMARÓN [SHT] NN%» y, en el mismo orden,
una imagen «Análisis proximal garantizado» por dieta."""
import datetime
import re

from bs4 import BeautifulSoup

import schema

EMPRESA = "ARECA"
TITULO = re.compile(r"^CAMAR[ÓO]N( SHT)? (\d+)\s*%$", re.I)
PROTEINA = re.compile(r"Prote[ií]na cruda m[ií]nima\s*(\d+(?:[.,]\d+)?)", re.I)
DECORATIVAS = re.compile(r"Property|logo|\.gif$|/55\.png$", re.I)
LINEAS_PELET = re.compile(r"L[ií]neas disponibles de alimentos? peletizados?:(.*?)(?:CAMAR[ÓO]N|$)", re.S | re.I)
DISTRIBUIDORA = re.compile(r"Distribuidora ARECA Honduras.{0,200}?Choluteca", re.S)


def verificar_distribuidora(home_html: str) -> None:
    texto = " ".join(BeautifulSoup(home_html, "lxml").get_text(" ").split())
    if not DISTRIBUIDORA.search(texto):
        raise ValueError("ARECA: la portada ya no lista la Distribuidora ARECA Honduras (Choluteca)")


def lineas_peletizadas(catalogo_html: str) -> set[str]:
    """Siglas de la lista «Líneas disponibles de alimentos peletizado: SHT: …» del catálogo."""
    texto = BeautifulSoup(catalogo_html, "lxml").get_text("\n")
    m = LINEAS_PELET.search(texto)
    return {s.upper() for s in re.findall(r"^\s*([A-Za-z]+)\s*:", m.group(1), re.M)} if m else set()


def imagenes_tabla(html: str) -> list[str]:
    urls = []
    for img in BeautifulSoup(html, "lxml").find_all("img"):
        src = img.get("data-src") or img.get("src") or ""
        if "/wp-content/uploads/" in src and not DECORATIVAS.search(src) and src not in urls:
            urls.append(src)
    return urls


def _titulos(html: str) -> list[tuple[str, float]]:
    vistos = []
    for s in BeautifulSoup(html, "lxml").find_all(string=TITULO):
        m = TITULO.match(" ".join(s.split()))
        nombre = f"Camarón{' SHT' if m.group(1) else ''} {m.group(2)}%"
        if nombre not in [n for n, _ in vistos]:
            vistos.append((nombre, schema.normalize_proteina(m.group(2))))
    return vistos


def parse_page(url: str, html: str, ocr_por_url: dict[str, str], peletizadas: set[str]) -> list[dict]:
    titulos = _titulos(html)
    fichas = [t for t in ocr_por_url.values() if re.search(r"cruda\s+m[ií]nima", t, re.I)]
    if not titulos or len(titulos) != len(fichas):
        raise ValueError(f"ARECA: {url} tiene {len(titulos)} títulos y {len(fichas)} fichas de análisis")
    texto = BeautifulSoup(html, "lxml").get_text(" ").lower()
    pelet = schema.normalize_presentacion("peletizado")
    rows = []
    for (nombre, prot_titulo), ficha in zip(titulos, fichas):
        row = schema.empty_record(EMPRESA)
        row.update(pais="honduras", nombre_producto=nombre, tipo_presentacion=pelet if "alimento peletizado" in texto or (" SHT " in nombre and "SHT" in peletizadas) else None, fuente_url=url,
                   fecha_extraccion=datetime.date.today().isoformat(), _etapas_detectadas=True)
        m = PROTEINA.search(ficha)
        candidatos = [(schema.normalize_proteina(m.group(1)) if m else None, "analisis"), (prot_titulo, "titulo")]
        schema.resolver_y_registrar(row, "proteina_pct", candidatos, schema.reglas_titulo_vs_analisis())
        rows.append(row)
    return rows
