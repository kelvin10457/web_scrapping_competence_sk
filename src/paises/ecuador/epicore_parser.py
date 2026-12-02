"""Fichas PDF de alimento de Epicore (Ecuador): una fila por variante o tamaño."""
import datetime
import re

import schema

EMPRESA = "Epicore"
FICHA = re.compile(r"https://www\.epicorebionetworks\.com/wp-content/uploads/[\w/]+/"
                   r"(?:EPIFEED-[A-Z0-9]+|EPIBAL-O|EPICAP-O|EPI-ALGAE)\.pdf")
OFICINA = re.compile(r"Epicore Ecuador S\.A\..{0,120}?Guayaquil", re.S)
PROT_GARANTIZADA = re.compile(r"prote[ií]nas?\s*\(?m[ií]n\.?\)?\.?\s*(\d+(?:\.\d+)?)\s*%", re.I)
PRESENTACION = re.compile(r"L[ÍI]QUIDO|MICROENCAPSULADO|MICROEXTRUIDO", re.I)
NUM = re.compile(r"^\d+(?:[.,]\d+)?$")


def verificar_oficina(home_html: str) -> None:
    texto = " ".join(re.sub(r"<[^>]+>", " ", home_html).split())
    if not OFICINA.search(texto):
        raise ValueError("Epicore: la portada ya no nombra a Epicore Ecuador S.A. (Guayaquil)")


def fichas_alimento(home_html: str) -> list[str]:
    return list(dict.fromkeys(FICHA.findall(home_html)))


def _mm(micras: str) -> str:
    return f"{int(micras) / 1000:g}"


def _variantes(nombre: str, plano: str) -> list[tuple[str, str | None, str | None]]:
    """[(nombre_producto, variante_tabla, tamano_mm)]"""
    if pares := re.findall(r"(LHF\d)\s*=\s*(\d+)\s*µm", plano):
        return [(f"{nombre.rsplit(' ', 1)[0]} {v}", v, _mm(t)) for v, t in pares]
    if m := re.search(r"Tamaños disponibles:([^.]*)", plano):
        out = []
        for a, b in re.findall(r"(\d+)(?:\s*-\s*(\d+))?\s*µm", m.group(1)):
            etiqueta = f"{a}-{b} µm" if b else a
            out.append((f"{nombre} {etiqueta}", None, f"{_mm(a)}-{_mm(b)}" if b else _mm(a)))
        return out
    if m := re.search(r"part[ií]culas[^.]*?de\s+(\d+)\s+a\s+(\d+)\s*µm", plano):
        return [(nombre, None, f"{_mm(m.group(1))}-{_mm(m.group(2))}")]
    return [(nombre, None, None)]


def _composicion(lineas: list[str], variante: str | None) -> float | None:
    """Proteína de la tabla de composición, en la columna de la variante o del producto húmedo."""
    if "Proteína (%)" not in lineas:
        return None
    i = lineas.index("Proteína (%)")
    cols = []
    for linea in reversed(lineas[:i]):
        if linea in ("Descripción", "Parámetros"):
            break
        cols.insert(0, linea)
    valores = [v for v in lineas[i + 1:i + 1 + len(cols)] if NUM.match(v)]
    if len(valores) != len(cols):
        return None
    if variante in cols:
        k = cols.index(variante)
    elif "Producto húmedo" in cols:
        k = cols.index("Producto húmedo")
    elif len(cols) == 1:
        k = 0
    else:
        return None
    return schema.normalize_proteina(valores[k])


def _seccion(lineas: list[str], inicio: str) -> str:
    out, dentro = [], False
    for linea in lineas:
        if linea.upper().startswith(inicio):
            dentro = True
            continue
        if dentro and linea.isupper() and len(linea) >= 6 and not re.search(r"\d", linea):
            break
        if dentro:
            out.append(linea)
    return " ".join(out)


def parse_ficha(url: str, texto: str) -> list[dict]:
    lineas = [l.strip() for l in texto.splitlines() if l.strip()]
    plano = " ".join(lineas)
    nombre_pdf = lineas[0].split()
    nombre = " ".join([nombre_pdf[0].title(), *nombre_pdf[1:]])
    i = lineas.index("Producto Veterinario de Uso Acuícola")
    j = next(k for k in range(i, len(lineas)) if lineas[k].startswith("Unlocking Nature"))
    subtitulo = " ".join(lineas[i + 1:j])
    m = PRESENTACION.search(subtitulo) or re.search(r"forma (l[íi]quida)", plano, re.I)
    presentacion = schema.normalize_presentacion(m.group(m.lastindex or 0).lower().replace("líquida", "líquido")) if m else None
    etapas = schema.detectar_etapas(subtitulo)
    prot = PROT_GARANTIZADA.search(plano)
    kgs = {float(x.replace(",", ".")) for x in re.findall(r"(\d+(?:[.,]\d+)?)\s*kg", _seccion(lineas, "PRESENTACIÓN"), re.I)}
    empaque = (int(k) if (k := kgs.pop()).is_integer() else k) if len(kgs) == 1 else None
    rows = []
    for nombre_producto, variante, tamano in _variantes(nombre, plano):
        row = schema.empty_record(EMPRESA)
        row.update(nombre_producto=nombre_producto, tamano_pellet_mm=tamano, tipo_presentacion=presentacion,
                   empaque_kg=empaque, fuente_url=url, fecha_extraccion=datetime.date.today().isoformat(),
                   _etapas_detectadas=True)
        if etapas:
            row.update(schema.columnas_etapa(etapas))
        candidatos = [(schema.normalize_proteina(prot.group(1)) if prot else None, "garantizado"),
                      (_composicion(lineas, variante), "composicion")]
        schema.resolver_y_registrar(row, "proteina_pct", candidatos, [schema.regla_preferir("garantizado")])
        rows.append(row)
    return rows
