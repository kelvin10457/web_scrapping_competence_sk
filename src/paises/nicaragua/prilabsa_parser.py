"""Parser de las fichas sueltas de www.prilabsa.com (R15.2).

Mismo criterio que el catálogo de Ecuador (R7.7): una fila por tamaño
publicado, proteína sólo si la ficha da un único valor, etapas de la ficha
completa. Pero las fichas sueltas tienen otro formato (verificado 2026-12-02),
así que los tamaños, la proteína y la presentación se leen con estos patrones:

- etiquetas encima de "MICRAS" a hasta 20 pt (Shrimp Meal: 15 pt; el catálogo, <12)
- ">50" (Larva Z-Plus y Larva AP 100; el catálogo dice "<50"): se publica tal cual
- tabla Higashimaru "Z1 ....No. 0....30/50...." -> "#0 30-50"
- "150 Micrones.....Mysis 3 a PL 5" (Z PRO)
- "Tamaño de partícula....<150, <250 y <350 μm" (Gold Feed)
- renglón bajo "Tamaño de partículas": "0.4 - 0.6 mm, 0.6 - 0.85 mm, 1 mm" (Pre-Mix)
- "Tamaño promedio de las partículas es de 20μ" (Espirulina)
- proteína "Proteína Cruda (mínimo)....50%" y "Proteína cruda....54% (mínima)"
"""
from __future__ import annotations

import re

import schema
from paises.ecuador import prilabsa_parser as pp

_PROT_RE = re.compile(
    r"Prote[ií]na\s*cruda\s*(?:\(m[ií]nim[ao]\))?\s*\.{2,}\s*(?:\(m[ií]nim[ao]\)\s*)?"
    r"(\d+(?:[.,]\d+)?(?:\s*-\s*\d+(?:[.,]\d+)?)?)\s*%", re.I)
_HIGASHIMARU_RE = re.compile(r"No\.\s*(\d)\s*\.+\s*(\d+)\s*/\s*(\d+)")
_MICRONES_RE = re.compile(r"^(\d+)\s*Micrones\b", re.I | re.M)
_TAMANO_PARTICULA_RE = re.compile(r"Tama[nñ]o de part[ií]cula\s*\.{2,}\s*([^\n]*?)\s*[μµ]m", re.I)
_TAMANO_PROMEDIO_RE = re.compile(r"Tama[nñ]o promedio de las part[ií]culas es de\s*(\d+)\s*[μµ]", re.I)
_MM_RE = re.compile(r"(\d+(?:\.\d+)?)\s*(?:-\s*(\d+(?:\.\d+)?)\s*)?mm")
_ASPECTO_RE = re.compile(r"Aspecto\s*\.{2,}\s*(\w+)", re.I)


def _mm(micras: str) -> str:
    return f"{float(micras) / 1000:g}"


def tamano(etiqueta: str) -> str | None:
    """Etiqueta en micras -> mm. Como R7.7, más ">N" (sólo mínimo publicado)."""
    e = " ".join(etiqueta.split())
    if m := re.fullmatch(r">\s*(\d+)", e):
        return ">" + _mm(m.group(1))
    return pp._tamano(e)


def etiquetas_micras(page, distancia: float = 20) -> list[str]:
    words = page.extract_words()
    out = []
    for m in (w for w in words if w["text"].upper().startswith("MICRA")):
        cx = (m["x0"] + m["x1"]) / 2
        arriba = [w for w in words if 0 < m["top"] - w["top"] < distancia
                  and abs((w["x0"] + w["x1"]) / 2 - cx) < 15]
        out.append(" ".join(w["text"] for w in sorted(arriba, key=lambda w: w["x0"])))
    return list(dict.fromkeys(e for e in out if e))


def tamanos(page, texto: str) -> list[tuple[str, str]]:
    """[(etiqueta con unidad, tamaño en mm)] en el primer formato que aparezca."""
    if out := [(f"{e} micras", t) for e in etiquetas_micras(page) if (t := tamano(e))]:
        return out
    if hallados := _HIGASHIMARU_RE.findall(texto):
        vistos = dict.fromkeys(hallados)
        return [(f"#{n} {a}-{b} micras", f"{_mm(a)}-{_mm(b)}") for n, a, b in vistos]
    if hallados := _MICRONES_RE.findall(texto):
        return [(f"{n} micras", _mm(n)) for n in dict.fromkeys(hallados)]
    if m := _TAMANO_PARTICULA_RE.search(texto):
        partes = re.findall(r"<\s*\d+|\d+\s*-\s*\d+|\d+", m.group(1))
        return [(f"{' '.join(p.split())} micras", t) for p in partes if (t := tamano(p))]
    renglones = pp.lineas(texto)
    for i, ln in enumerate(renglones[:-1]):
        if re.fullmatch(r"Tama[nñ]o de part[ií]culas", ln, re.I):
            return [(f"{a}-{b} mm" if b else f"{a} mm", f"{a}-{b}" if b else a)
                    for a, b in _MM_RE.findall(renglones[i + 1])]
    if m := _TAMANO_PROMEDIO_RE.search(texto):
        return [(f"{m.group(1)} micras", _mm(m.group(1)))]
    return []


def proteina(texto: str) -> float | None:
    valores = [schema.normalize_proteina(v) for v in _PROT_RE.findall(texto)]
    return valores[0] if valores and None not in valores and len(set(valores)) == 1 else None


def _presentacion(paren: str | None, segundo: str, texto: str) -> str | None:
    """Paréntesis del título -> segundo renglón de una sola palabra, con o sin
    paréntesis ("(Microparticulados)", "MICROENCAPSULADOS") -> "Aspecto ...."
    -> MICROPARTICULADO en mayúsculas."""
    for candidato in (paren, m.group(1) if (m := re.fullmatch(r"\(?(\w+)\)?", segundo)) else None,
                      m.group(1) if (m := _ASPECTO_RE.search(texto)) else None):
        if candidato and candidato.strip().upper() not in {v.upper() for v in pp.FABRICANTES.values()}:
            return schema.normalize_presentacion(re.sub(r"s$", "", candidato.strip(), flags=re.I).capitalize())
    if re.search(r"\bMICROPARTICULADO\b", texto):
        return "Microparticulado"
    return None


def registros(page, texto: str, empresa: str, url: str, hoy: str) -> list[dict]:
    renglones = pp.lineas(texto)
    if not renglones:
        return []
    m = pp._TITULO_RE.match(renglones[0])
    ficha, paren = (m.group(1).strip(), m.group(2)) if m else (renglones[0], None)
    tipo = pp._PRESENTACION_EXTRA.get(ficha.upper()) or _presentacion(
        paren, renglones[1] if len(renglones) > 1 else "", texto)
    base = schema.empty_record(empresa)
    base.update(schema.columnas_etapa(schema.detectar_etapas(pp._ENCABEZADO_TABLA_RE.sub(" ", texto))))
    base.update({"_etapas_detectadas": True, "_ficha": ficha, "fuente_url": url,
                 "fecha_extraccion": hoy, "proteina_pct": proteina(texto),
                 "empaque_kg": pp._empaque(texto), "tipo_presentacion": tipo})
    out = []
    for etiqueta, mm in tamanos(page, texto) or [(None, None)]:
        r = dict(base)
        r["nombre_producto"] = f"{ficha} {etiqueta}" if etiqueta else ficha
        r["tamano_pellet_mm"] = mm
        out.append(r)
    return out
