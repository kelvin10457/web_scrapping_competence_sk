"""Bloques de PRODUCTOS: título en <strong> y una línea «NN% proteínas» por variante."""
import datetime
import re

from bs4 import BeautifulSoup

import schema

PRODUCTO = re.compile(r"^(migaja|micropellet)\b", re.I)
PROTEINA = re.compile(r"(\d+(?:[.,]\d+)?)\s*%\s*prote[ií]nas?", re.I)


def parse_page(url: str, html: str) -> list[dict]:
    rows = []
    for bloque in BeautifulSoup(html, "lxml").select("div[id^=page97_htmltext]"):
        titulo = bloque.find("strong")
        nombre = " ".join(titulo.get_text(" ", strip=True).split()) if titulo else ""
        if not PRODUCTO.match(nombre):
            continue  # Pulido/Cascarilla de arroz y el texto de Diatosil.
        nombre = nombre.title()
        vistos = []
        for valor in PROTEINA.findall(bloque.get_text(" ")):
            if (prot := schema.normalize_proteina(valor)) in vistos:
                continue  # Migaja Estándar repite «40% proteínas».
            vistos.append(prot)
            row = schema.empty_record("Yorba")
            row.update(nombre_producto=f"{nombre} {prot:g}%", proteina_pct=prot,
                       tipo_presentacion=schema.normalize_presentacion(nombre.split()[0]),
                       fuente_url=url, fecha_extraccion=datetime.date.today().isoformat(),
                       _etapas_detectadas=True)
            rows.append(row)
    return rows
