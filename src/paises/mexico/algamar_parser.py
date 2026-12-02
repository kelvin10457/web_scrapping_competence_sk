"""Ficha técnica de Algamaron (OCR): tabla PRODUCTO | PRESENTACION | TAMAÑO DE PARTICULA | USO RECOMENDADO."""
import datetime
import re
import unicodedata

import schema

FILA = re.compile(r"\b(MICROPELLET|PELLET)\s+(\d+/\d+)\s+(\d+(?:[.,]\d+)?)\s+(\d+(?:[.,]\d+)?)\s*mm\s*\*\s*"
                  r"\d+(?:[.,]\d+)?\s*mm\s+(DE\s*\d.*?GRAMOS(?:\s+A LA COSECHA)?)", re.I)


def _sin_tildes(texto):
    return unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()


def parse_ficha(url: str, texto: str) -> list[dict]:
    texto = " ".join(texto.split())
    plano = _sin_tildes(texto)
    if not (re.search(r"ALGAMAR", plano) and re.search(r"camaron", plano, re.I) and "FICHA TECNICA" in plano):
        return []
    tipo = schema.detect_tecnologia(plano)  # «pellet extruído (EP)»
    rows = []
    for presentacion, variante, saco, diametro, uso in FILA.findall(texto):
        row = schema.empty_record("AlgaMar")
        row.update(nombre_producto=f"Algamaron {presentacion.title()} {variante}", fuente_url=url,
                   fecha_extraccion=datetime.date.today().isoformat(), tipo_presentacion=tipo,
                   tamano_pellet_mm=f"{float(diametro.replace(',', '.')):g}",
                   empaque_kg=f"{float(saco.replace(',', '.')):g}", _etapas_detectadas=True)
        # Proteína: la ficha da un rango (25-35 %) y «30/35» no está rotulado: vacío.
        row.update(schema.columnas_etapa(schema.detectar_etapas(uso)))
        rows.append(row)
    return rows
