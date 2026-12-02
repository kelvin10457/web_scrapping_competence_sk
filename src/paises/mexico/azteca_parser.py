"""Tarjetas .product-card de la grilla bajo «Nuestras Versiones de Alimento»: <h3> nombre, rótulo de etapa, descripción y «Saco de NN Kg»."""
import datetime
import re

from bs4 import BeautifulSoup

import schema

PROTEINA = re.compile(r"\((\d+(?:[.,]\d+)?)\s*%")
SACO = re.compile(r"Saco de\s*(\d+(?:[.,]\d+)?)\s*kg", re.I)


def parse_page(url: str, html: str) -> list[dict]:
    rows = []
    titulo = BeautifulSoup(html, "lxml").find("h2", string=re.compile(r"Versiones de Alimento", re.I))
    grilla = titulo.find_next(class_="product-grid") if titulo else None
    # Las tarjetas de la grilla anterior describen el proceso de la planta, no productos.
    for tarjeta in grilla.select(".product-card") if grilla else []:
        if not (h3 := tarjeta.find("h3")):
            continue
        texto = " ".join(tarjeta.get_text(" ", strip=True).split())
        row = schema.empty_record("Nutrimentos Acuícolas Azteca")
        row.update(nombre_producto=h3.get_text(" ", strip=True), fuente_url=url,
                   fecha_extraccion=datetime.date.today().isoformat(), _etapas_detectadas=True)
        if m := PROTEINA.search(texto):
            row["proteina_pct"] = schema.normalize_proteina(m[1])
        if m := SACO.search(texto):
            row["empaque_kg"] = f"{float(m[1].replace(',', '.')):g}"
        if re.search(r"micro-?\s*pellets?", texto, re.I):
            row["tipo_presentacion"] = schema.normalize_presentacion("Micropellet")
        row.update(schema.columnas_etapa(schema.detectar_etapas(texto)))
        rows.append(row)
    return rows
