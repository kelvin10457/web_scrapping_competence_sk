"""Sólo dietas identificables en su ficha mexicana; nunca leer tarjetas relacionadas."""
import datetime
import hashlib
import re

from bs4 import BeautifulSoup

import schema

# Rótulo fotografiado en México. Una imagen reemplazada requiere releer la etiqueta.
ETIQUETA_MEM_NATURE = "194c443367ac86ecf9470cc66cfd5bad4ec228182aaacae11db1a6384a1eaa22"
USO_CAMARON = re.compile(
    r"(?:para (?:larvas de |criaderos de )?|ingerido inmediatamente por la larva de |"
    r"maduración del |etapas de la vida de los )camar[oó]n(?:es)?\b", re.I)


def _tipo(texto):
    for patron, tipo in ((r"micro\s*extru", "Microextruido"),
                         (r"micro(?:en)?capsul", "Microencapsulado"),
                         (r"micro\s*part[ií]culas", "Microparticulado"),
                         (r"quistes de artemia", "Quistes de artemia")):
        if re.search(patron, texto, re.I):
            return schema.normalize_presentacion(tipo)
    return schema.detect_tecnologia(texto)


def _biospheres(base, titulo, pdf):
    # En el OCR multicolumna, Zoea y Mysis pueden aparecer lejos del encabezado.
    rangos = re.findall(r"\b(Zoea|Mysis|PL\s*\d+)\s*\((\d+)\s*[-–]\s*(\d+)\s*[µμu]m\)", pdf, re.I)
    empaques = re.findall(r"Botes de ([\d.]+)\s*(kg|g)\s*\([^)]*\)\s*o cubetas de\s*([\d.]+)\s*kg"
                          r"\s+(?:para|de)\s+(Zoea y Mysis|PL\s*\d+ y PL[0-9o ]+)", pdf, re.I)
    por_variante = {}
    for bote, unidad, cubeta, grupo in empaques:
        peso = float(bote) / (1000 if unidad.lower() == "g" else 1)
        for variante in grupo.split(" y "):
            clave = variante.casefold().replace(" ", "")
            if clave.startswith("pl"):
                # Lectura de PL300 en ENVASADO (contrastada con la imagen).
                clave = "pl300" if clave == "pl3o0o" else clave.replace("o", "0")
            por_variante[clave] = f"{peso:g},{float(cubeta):g}"

    rows = []
    for variante, minimo, maximo in rangos:
        nombre = "Bernaqua BioSpheres " + variante
        row = dict(base, nombre_producto=nombre, tamano_pellet_mm=f"{int(minimo)/1000:g}-{int(maximo)/1000:g}",
                   empaque_kg=por_variante.get(variante.casefold().replace(" ", "")))
        row.update(schema.columnas_etapa(schema.detectar_etapas(variante)))
        if variante == "PL 150" and re.search(r"\bPL 50\b", titulo, re.I):
            schema.resolver_y_registrar(row, "nombre_producto",
                                        [(nombre, "tamaños_pdf"), ("Bernaqua BioSpheres PL 50", "titulo")],
                                        [schema.regla_preferir("tamaños_pdf")])
        rows.append(row)
    if len(rows) != 4 or len({r["nombre_producto"] for r in rows}) != 4:
        raise ValueError("BioSpheres: revisar los cuatro calibres de la ficha mexicana")
    return rows


def parse_product(url, html, pdf="", etiqueta=b""):
    contenido = BeautifulSoup(html, "lxml").select_one("article .entry-content")
    if not contenido or not (h1 := contenido.select_one(".who-pattern-product-leading h1")):
        return []
    titulo = h1.get_text(" ", strip=True).replace("®", "").strip()
    for tarjeta in contenido.select("article.card-product"):
        tarjeta.decompose()
    texto = " ".join(p.get_text(" ", strip=True) for p in contenido.select("p, li"))
    if titulo.casefold() == "artemia cysts" and "biospheres" in texto.casefold():
        return []
    if titulo.casefold() == "mem nature" and hashlib.sha256(etiqueta).hexdigest() == ETIQUETA_MEM_NATURE:
        texto += " Alimento complementario para larvas de camarón y postlarvas."
    if not USO_CAMARON.search(texto):
        return []

    row = schema.empty_record("Bernaqua")
    row.update(nombre_producto="Bernaqua " + titulo, fuente_url=url, fecha_extraccion=datetime.date.today().isoformat(),
               tipo_presentacion=_tipo(titulo + " " + texto), _etapas_detectadas=True)
    row.update(schema.columnas_etapa(schema.detectar_etapas(texto)))
    for p in contenido.select(".who-pattern-product-properties p"):
        if p.get_text(strip=True).casefold() == "proteína" and (valor := p.find_previous_sibling("p")):
            row["proteina_pct"] = schema.normalize_proteina(valor.get_text(strip=True))
    if titulo.casefold().startswith("biospheres"):
        return _biospheres(row, titulo, pdf)
    if titulo.casefold() == "royal oyster" and pdf.lstrip().upper().startswith("ROYAL OYSTER"):
        if m := re.search(r"TAMAÑOS DISPONIBLES\s+ENVASADO\s+([\d.]+) mm\s+Botes de ([\d.]+) kg", pdf, re.I):
            row.update(tamano_pellet_mm=f"{float(m[1]):g}", empaque_kg=f"{float(m[2]):g}")
        row["tipo_presentacion"] = schema.detect_tecnologia(pdf)
    return [row]
