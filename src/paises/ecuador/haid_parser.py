"""Parser de HAID: HTML de pagina de producto + texto de la ficha tecnica
PDF (nativo u OCR) -> dict con el esquema unificado.

HAID publica sus fichas en 2 plantillas distintas (marca HAID base vs.
sub-marca "Shrimpy") pero ambas comparten las mismas etiquetas de campo
(Humedad/Proteina/Grasa/Fibra/Ceniza, Empaque+kg, tamanos en mm), por lo
que un solo set de regex por keyword de linea sirve para las dos.
"""
from __future__ import annotations

import datetime
import re
import sys
from pathlib import Path
from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import schema  # noqa: E402
from paises.ecuador import haid_scraper as sc  # noqa: E402

# Fallback de etapa cuando ni el texto de la ficha (marcador de peso) ni las
# reglas genericas de schema.normalize_etapa resuelven el caso. Solo aplica
# a "starter": su ficha describe el rango en gramos directamente (1 a 3 g)
# sin mencionar "PL" ni "tamano de mercado/cosecha", pero HAID lo agrupa en
# su propio sitio bajo el tab "Iniciadores" junto a Starter Pro, y su rango
# de peso es continuacion directa del de Starter Pro (que si se resuelve a
# 'precria' via el marcador PL10). Ver docs/historico/MEMORY.md.
_ETAPA_FALLBACK_BY_SLUG = {"starter": "precria"}

_REPRODUCTOR_MARKER = re.compile(r"reproductor|broodstock|maduraci[oó]n", re.I)
_PL10_MARKER = re.compile(r"\bpl\s?10\b", re.I)
_EARLY_MARKER = re.compile(r"post\s*larva|\bpl\s?\d+\b", re.I)
_LATE_MARKER = re.compile(r"tama[ñn]o de mercado|hasta\s+la\s+cosecha|hasta\s+cosecha|\bengorde\b", re.I)


def _infer_etapa(slug: str, text: str) -> str | None:
    """Ya NO prioriza el marcador de enfermedad (ver _detect_es_producto_de_salud):
    un producto con funcion terapeutica (ej. Fitness, "camarones juveniles
    y engorde que... previene enfermedades") no tiene una etapa propia por
    ser 'salud' -- devolverla aca antes descartaba la etapa real que el
    mismo texto tambien describia (hallazgo del usuario 2026-09-02, ver
    docs/historico/MEMORY.md)."""
    if _REPRODUCTOR_MARKER.search(text):
        return "reproductores"
    late = bool(_LATE_MARKER.search(text))
    if _PL10_MARKER.search(text) and not late:
        return "precria"
    early = bool(_EARLY_MARKER.search(text))
    if early and not late:
        return "larva"
    if late and not early:
        return "engorde"
    return _ETAPA_FALLBACK_BY_SLUG.get(slug)


def _line_number(text: str, label: str) -> float | None:
    for line in text.splitlines():
        if re.search(label, line, re.I):
            m = re.search(r"\d+(?:[.,]\d+)?", line)
            if m:
                return schema.normalize_proteina(m.group(0))
    return None


def _extract_pellet_mm(text: str) -> str | None:
    nums = re.findall(r"(\d+(?:\.\d+)?)\s*mm", text, re.I)
    if not nums:
        return None
    unique_values = sorted({float(n) for n in nums})
    return ",".join(f"{v:.1f}" for v in unique_values)


def _extract_empaque_kg(text: str) -> str | None:
    m = re.search(
        r"empaque\s*[:\n]?(.*?)(?:condiciones de (?:conservaci[oó]n|almacenamiento))",
        text,
        re.I | re.S,
    )
    if not m:
        return None
    kgs = re.findall(r"(\d+(?:\.\d+)?)\s*kg", m.group(1), re.I)
    return ",".join(f"{v:g}" for v in sorted({float(k) for k in kgs})) if kgs else None


_EMPAQUE_SENTENCE_RE = re.compile(
    r"(\d+(?:\.\d+)?)\s*kg\s+para\s+(?:el\s+di[aá]metro|los\s+di[aá]metros)\s*(.+?)\.(?!\d)",
    re.I | re.S,
)
_MM_RE = re.compile(r"(\d+(?:\.\d+)?)\s*mm", re.I)


def _extract_empaque_pairs(text: str) -> dict[float, str]:
    """Extrae kg por tamano cuando la ficha lo desglosa explicitamente por
    diametro -- caso real HAID Starter Pro: "10kg para los diametros #0 -
    0.3mm, #1 - 0.5mm" / "25kg para el diametro #2 - 0.8mm" (dos sacos
    distintos para el mismo producto, hallazgo del usuario 2026-09-02).
    El "(?!\\d)" evita que el "." decimal de "0.3mm" se confunda con el
    punto final de la oracion. Devuelve {} si la ficha NO tiene esa frase
    (la mayoria de fichas HAID -- Starter/Happiness/Fitness -- usan un solo
    peso para todos sus tamanos sin desglosar por diametro); en ese caso el
    llamador debe seguir usando _extract_empaque_kg(), no forzar nada aca.
    Confirmado con el texto real (incluye ruido de OCR) de las 6 fichas:
    Speed y Happiness Plus SI tienen esta frase pero con un solo kg para
    varios diametros -- da el mismo resultado que _extract_empaque_kg, no
    cambia nada para esos dos."""
    pairs: dict[float, str] = {}
    for m in _EMPAQUE_SENTENCE_RE.finditer(text or ""):
        kg = m.group(1)
        for size_m in _MM_RE.finditer(m.group(2)):
            pairs[float(size_m.group(1))] = kg
    return pairs


def _extract_descripcion(text: str) -> str:
    m = re.search(
        r"descripci[oó]n del producto\s*:?\s*\n?(.*?)(?:ingredientes|composici[oó]n)",
        text,
        re.I | re.S,
    )
    return " ".join(m.group(1).split()) if m else ""


def _extract_recomendaciones(text: str) -> str:
    m = re.search(r"recomendaciones de uso\s*:?\s*\n?(.*?)(?:responsable t[eé]cnico|lotizaci[oó]n)", text, re.I | re.S)
    return " ".join(m.group(1).split()) if m else ""


def _tabla_uso(soup, slug):
    """Parejas calibre–proteína de la línea, no pesos del camarón ni tarjetas vecinas."""
    titulo = soup.find(["h2", "h3"], string=re.compile(r"^\s*Tabla de sugerencia de uso\s*$", re.I))
    section = titulo.find_parent("section") if titulo else None
    if section:
        patron = re.compile(re.escape(slug.replace("-", " ")) +
                            r"\s+(\d+(?:[.,]\d+)?)\s*[–—-]\s*(\d+(?:[.,]\d+)?)\s*%", re.I)
        for texto in section.stripped_strings:
            if m := patron.fullmatch(texto):
                yield float(m[1].replace(",", ".")), schema.normalize_proteina(m[2])


def parse_product(url: str, html: str, pdf_bytes: bytes | None) -> list[dict]:
    """Una fila por calibre y grado. Cada ficha PDF describe una fórmula;
    la tabla comercial de la página puede enumerar otros grados o calibres."""
    record = schema.empty_record("HAID")
    record["fuente_url"] = url
    record["fecha_extraccion"] = datetime.date.today().isoformat()

    slug = url.rstrip("/").rsplit("/", 1)[-1]
    title_match = re.search(r'property="og:title" content="([^"]+)"', html)
    nombre = title_match.group(1).strip() if title_match else slug.replace("-", " ").title()
    # El sitio redisenado (2026-10) agrega el sufijo del sitio al og:title.
    nombre = re.sub(r"\s+[-|–]\s+Haid Ecuador\s*$", "", nombre, flags=re.I)
    record["nombre_producto"] = f"HAID {nombre}"

    pdf_text = ""
    if pdf_bytes:
        pdf_text, _used_ocr = sc.extract_pdf_text(pdf_bytes)

    record["proteina_pct"] = _line_number(pdf_text, r"prote[ií]na")

    pellet_from_pdf = _extract_pellet_mm(pdf_text)
    pellet_from_html = _extract_pellet_mm(html)
    record["tamano_pellet_mm"] = pellet_from_pdf or pellet_from_html

    record["tipo_presentacion"] = schema.detect_tecnologia(pdf_text)
    # La página de Starter Pro precisa «Alimento micro extruido» para el
    # mismo producto que la ficha describe genéricamente como extruido.
    soup = BeautifulSoup(html, "html.parser")
    encabezado = soup.select_one("main h1")
    intro = encabezado.find_next_sibling() if encabezado else None
    if intro and re.match(r"Alimento micro\s?extruido\b", intro.get_text(" ", strip=True), re.I):
        record["tipo_presentacion"] = "Microextruido"
    record["empaque_kg"] = _extract_empaque_kg(pdf_text)
    empaque_por_tamano = _extract_empaque_pairs(pdf_text)

    descripcion = _extract_descripcion(pdf_text)
    recomendaciones = _extract_recomendaciones(pdf_text)

    etapa_text = f"{descripcion} {recomendaciones}"
    record["es_producto_de_salud"] = schema.detect_es_producto_de_salud(etapa_text)

    # R4.3: las etapa_* marcan todas las etapas que nombra la fuente: el slug
    # mas la descripcion y las recomendaciones del PDF, como Nicovita
    # (decision del usuario 2026-10-29). Los gramos no se traducen a etapa.
    record.update(schema.columnas_etapa(schema.detectar_etapas(f"{slug.replace('-', ' ')} {etapa_text}")))
    record["_etapas_detectadas"] = True

    tamanos = [t for t in (record["tamano_pellet_mm"] or "").split(",") if t]
    records = []
    for tamano in tamanos:
        row = dict(record)
        row["tamano_pellet_mm"] = tamano
        if empaque_por_tamano:
            row["empaque_kg"] = empaque_por_tamano.get(float(tamano), record["empaque_kg"])
        records.append(row)
    vistos = {(float(r["tamano_pellet_mm"]), r["proteina_pct"]) for r in records}
    for tamano, proteina in _tabla_uso(soup, slug):
        if proteina is None or (tamano, proteina) in vistos:
            continue
        vistos.add((tamano, proteina))
        # La tabla nombra el SKU, pero no publica tecnología, saco ni análisis
        # de esta variante. No copiar los de la fórmula descrita en el PDF.
        row = schema.empty_record("HAID")
        for campo in ("nombre_producto", "fuente_url", "fecha_extraccion"):
            row[campo] = record[campo]
        row.update(tamano_pellet_mm=str(tamano), proteina_pct=proteina, _etapas_detectadas=True)
        records.append(row)
    return records or [record]
