"""MateMAX: ficha de Sea Technology; titular contrastado con MIDA RA-2550-25."""
import datetime
import re

from bs4 import BeautifulSoup

import schema


def parse_page(url: str, html: str) -> list[dict]:
    soup = BeautifulSoup(html, "lxml")
    titulo = soup.select_one('[data-elementor-type="wp-page"] h1')
    if titulo is None or titulo.get_text(strip=True).casefold() != "matemax":
        return []
    seccion = titulo.find_parent("section")
    detalle = seccion.select_one(".elementor-widget-text-editor") if seccion else None
    if detalle is None:
        return []
    descripcion = " ".join(p.get_text(" ", strip=True) for p in detalle.find_all("p"))
    uso = seccion.select_one(".elementor-cta__description")
    etapas = schema.detectar_etapas(uso.get_text(" ", strip=True) if uso else descripcion)

    # Los kg sólo se leen de la lista de empaques de la ficha.
    encabezado = detalle.find("h3", string=re.compile(r"^\s*presentación\s*$", re.I))
    lista = encabezado.find_next_sibling("ul") if encabezado else None
    pesos = re.findall(r"(\d+(?:[.,]\d+)?)\s*kg\b", lista.get_text(" ") if lista else "", re.I)
    record = schema.empty_record("Farallon Aquaculture")
    record.update(nombre_producto="MateMAX", tipo_presentacion=schema.detect_tecnologia(descripcion),
                  empaque_kg=",".join(pesos) or None, fuente_url=url,
                  fecha_extraccion=datetime.date.today().isoformat(), _etapas_detectadas=True)
    record.update(schema.columnas_etapa(etapas))
    return [record]
