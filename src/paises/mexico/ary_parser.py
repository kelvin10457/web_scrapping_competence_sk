"""Pestañas «Camarón NN/G» de las páginas de cultivo de ARY.

Cada pestaña trae la proteína mínima y un enlace «Descargar ficha técnica». Varias
pestañas enlazan por error la ficha del 40/9 Starter: la ficha solo se usa si su
«Nombre del producto» lleva la misma relación NN/G que la pestaña.
"""
import datetime
import re

from bs4 import BeautifulSoup

import schema

EMPRESA = "ARY Agroindustrial"
LINEAS = {"cultivo-semi-intensivo": "Cultivo semi intensivo", "cultivo-intensivo": "Cultivo intensivo"}
RELACION = re.compile(r"(\d+)\s*/\s*(\d+)")
PROTEINA_WEB = re.compile(r"Prote[ií]na.*?M[ií]nimo\s*(\d+(?:[.,]\d+)?)\s*%", re.S)
NOMBRE_FICHA = re.compile(r"Nombre del producto:\s*ARY TOTAL NUTRITION\s+(\d+/\d+)\s+(.*?)\s+(\d+(?:\.\d+)?)\s*MM", re.I)
PROTEINA_FICHA = re.compile(r"PROTEINA CRUDA,\s*M[ÍI]NIMO\s*(\d+(?:\.\d+)?)\s*%", re.I)
EMPAQUE = re.compile(r"Sacos de polipropileno de\s*(\d+)\s*kg", re.I)


def _pestanas(html: str):
    soup = BeautifulSoup(html, "lxml")
    for item in soup.select(".gdlr-core-tab-item"):
        titulos = {t["data-tab-id"]: " ".join(t.get_text(" ", strip=True).split())
                   for t in item.select(".gdlr-core-tab-item-title")}
        for contenido in item.select(".gdlr-core-tab-item-content"):
            titulo = titulos.get(contenido.get("data-tab-id"), "")
            if titulo.startswith("Camarón") and RELACION.search(titulo):
                yield titulo, contenido


def enlaces_fichas(html: str) -> list[str]:
    enlaces = []
    for _, contenido in _pestanas(html):
        for a in contenido.select("a[href$='.pdf']"):
            if "ficha" in a.get_text(" ", strip=True).lower() and a["href"] not in enlaces:
                enlaces.append(a["href"])
    return enlaces


def _ficha_valida(texto: str, relacion: str):
    m = NOMBRE_FICHA.search(texto or "")
    if not m or m.group(1) != relacion:
        return None
    prot = PROTEINA_FICHA.search(texto)
    presentacion = schema.normalize_presentacion(m.group(2).title())
    return {"presentacion": presentacion if presentacion in schema.TIPO_PRESENTACION_OFICIAL | {"Micropellet"} else None,
            "tamano": f"{float(m.group(3)):g}",
            "proteina": schema.normalize_proteina(prot.group(1)) if prot else None}


def parse_page(url: str, html: str, fichas: dict[str, str]) -> list[dict]:
    pestanas = list(_pestanas(html))
    if not pestanas:
        raise ValueError(f"ARY: {url} no trae la sección de pestañas «Camarón NN/G»")
    linea = LINEAS[url.rsplit("=", 1)[1]]
    texto = BeautifulSoup(html, "lxml").get_text(" ")
    empaque = int(m.group(1)) if (m := EMPAQUE.search(texto)) else None
    rows = []
    for titulo, contenido in pestanas:
        relacion = "/".join(RELACION.search(titulo).groups())
        row = schema.empty_record(EMPRESA)
        row.update(nombre_producto=f"{titulo} {linea}", empaque_kg=empaque, fuente_url=url,
                   fecha_extraccion=datetime.date.today().isoformat(), _etapas_detectadas=True)
        web = PROTEINA_WEB.search(contenido.get_text(" "))
        candidatos = [(schema.normalize_proteina(web.group(1)) if web else None, "pagina")]
        enlace = next((a["href"] for a in contenido.select("a[href$='.pdf']")
                       if "ficha" in a.get_text(" ", strip=True).lower()), None)
        if ficha := _ficha_valida(fichas.get(enlace, ""), relacion):
            row.update(tipo_presentacion=ficha["presentacion"], tamano_pellet_mm=ficha["tamano"])
            candidatos.append((ficha["proteina"], "ficha"))
        schema.resolver_y_registrar(row, "proteina_pct", candidatos, [schema.regla_preferir("pagina")])
        rows.append(row)
    return rows
