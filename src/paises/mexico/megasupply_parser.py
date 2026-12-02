"""Fichas de Mega-Supply en el catálogo de Acuaequipos. Cada página se asigna a su
producto por el texto; MegaSphe ocupa dos páginas (ficha y tabla de tamaños)."""
import datetime
import re

import schema

EMPRESA = "Megasupply"  # Grafía de Ecuador (paises/ecuador/megasupply).
UM = r"\s*[µμ]\s*m"
LIKUID = re.compile(r"\b([ABC])\s*\((\d+)\s*-\s*(\d+)" + UM + r"\)")
PROTEINA = re.compile(r"(?:Proteína\s*\[min\.\]|ANÁLISIS GARANTIZADO).*?(\d+(?:\.\d+)?)\s*%", re.S)
PROTEINA_LIKUID = re.compile(r"HUFA\s*\[min\]\s*(?:MegaLikuid\s*)?[ABC]?\s*(\d+(?:\.\d+)?)")


def _plano(texto):
    return " ".join(texto.split())


def _mm(a, b):
    return f"{int(a) / 1000:g}-{int(b) / 1000:g}"


def _kg(texto):
    return ",".join(f"{float(n):g}" for n in re.findall(r"\d+(?:\.\d+)?", texto)) or None


def _producto(texto):
    if "MegaLikuid" in texto and (m := LIKUID.search(texto)):
        return "MegaLikuid " + m[1]
    for clave, nombre in (("Tamaño MegaSphe", "MegaSphe"), ("MegaSphe®", "MegaSphe"),
                          ("MegaFlake®", "MegaFlake"), ("MEGATURE-M", "MEGATURE-M")):
        if clave in texto:
            return nombre
    return None


def _base(nombre, url, pagina, texto, tipo):
    row = schema.empty_record(EMPRESA)
    row.update(nombre_producto=nombre, fuente_url=f"{url}#page={pagina}",
               fecha_extraccion=datetime.date.today().isoformat(),
               tipo_presentacion=schema.normalize_presentacion(tipo), _etapas_detectadas=True)
    if m := PROTEINA.search(texto):
        row["proteina_pct"] = schema.normalize_proteina(m[1])
    row.update(schema.columnas_etapa(schema.detectar_etapas(texto)))
    return row


def _megasphe(url, pagina, texto):
    plano = _plano(texto)
    disponibles = re.search(r"TAMAÑOS DISPONIBLES(.*?)EMPAQUE", plano)
    if not disponibles:
        return []
    empaque_por_tamano = {}
    for pesos, tamanos in re.findall(r"Envases[^:]*?de ([\d kgy,]+?)\s*:\s*\(([^)]*)\)", plano):
        for a, b in re.findall(r"(\d+)\s*-\s*(\d+)" + UM, tamanos):
            empaque_por_tamano.setdefault((a, b), []).append(_kg(pesos))
    rows = []
    for a, b in re.findall(r"(\d+)\s*-\s*(\d+)" + UM, disponibles[1]):
        row = _base(f"MegaSphe {a}-{b} µm", url, pagina, texto, "Microextruido")
        row.update(tamano_pellet_mm=_mm(a, b), empaque_kg=",".join(empaque_por_tamano.get((a, b), [])) or None)
        rows.append(row)
    return rows


def parse_catalogo(url: str, paginas: list[tuple[int, str]]) -> list[dict]:
    fichas = {}  # nombre -> (primera página, texto unido)
    for numero, texto in sorted(paginas):
        if nombre := _producto(texto):
            pagina, previo = fichas.get(nombre, (numero, ""))
            fichas[nombre] = (pagina, previo + "\n" + texto)

    rows = []
    if "MegaSphe" in fichas:
        rows += _megasphe(url, *fichas["MegaSphe"])
    if "MegaFlake" in fichas:
        pagina, texto = fichas["MegaFlake"]
        row = _base("MegaFlake", url, pagina, texto, "Hojuela")
        if m := re.search(r"Balde con ([\d, o]+?)\s*kg", _plano(texto)):
            row["empaque_kg"] = _kg(m[1])
        rows.append(row)
    if "MEGATURE-M" in fichas:
        pagina, texto = fichas["MEGATURE-M"]
        row = _base("MEGATURE-M", url, pagina, texto, "Pellet" if re.search(r"forma de\s+pellets", texto) else None)
        if m := re.search(r"PRESENTACIÓN\s*\.?\s*(Balde de .*? kg y caja de \d+ kg)", _plano(texto)):
            row["empaque_kg"] = _kg(m[1])
        rows.append(row)
    for letra in "ABC":
        if (nombre := "MegaLikuid " + letra) in fichas:
            pagina, texto = fichas[nombre]
            row = _base(nombre, url, pagina, texto, schema.detect_tecnologia(texto))
            m = LIKUID.search(texto)
            row["tamano_pellet_mm"] = _mm(m[2], m[3])
            p = PROTEINA_LIKUID.search(texto)  # % en peso húmedo, como en Ecuador.
            row["proteina_pct"] = schema.normalize_proteina(p[1]) if p else None
            rows.append(row)
    return rows
