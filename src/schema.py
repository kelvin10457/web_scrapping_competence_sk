"""Esquema unificado de datos para el pipeline de scraping de competencia.

Ver docs/historico/PLAN.md § 3 para el diseño completo. Este modulo define:
- La lista de columnas del esquema unificado (mismo orden para los 4 CSV + master.csv).
- `normalize_etapa`: mapea el texto de etapa de cada empresa a los valores
  categoricos normalizados usados para poder filtrar entre empresas.
- `empty_record`: dict con todas las columnas en None, para que cada parser
  solo tenga que llenar lo que realmente encontro (evita inventar/inferir).
"""
from __future__ import annotations

import re
import unicodedata
from urllib.parse import urlsplit

# Orden exacto de columnas para todos los CSV (por empresa y master.csv).
# Paises validos para la columna "pais" (docs/historico/PLAN_REGIONAL.md 2.1): pais donde se
# vende/publica el producto, no donde se fabrica.
PAIS_VALUES = ("ecuador", "honduras", "nicaragua", "panama", "mexico", "peru")

SCHEMA_COLUMNS = [
    # Identificacion
    "pais",
    "empresa",
    "nombre_producto",
    "es_producto_de_salud",
    "etapa_reproductores",
    "etapa_larva",
    "etapa_post_larva",
    "etapa_precria",
    "etapa_post_transferencia",
    "etapa_engorde",
    "etapa_skt",
    "tamano_pellet_mm",
    "particula_min_mm",
    "particula_max_mm",
    "tipo_presentacion",
    "empaque_kg",
    # Composicion nutricional
    "proteina_pct",
    # Metadata
    "fuente_url",
    "fecha_extraccion",
]

# Columnas que representan un numero real (para promediar/filtrar/graficar),
# a diferencia de tamano_pellet_mm (mezcla numero suelto y rango como texto
# a proposito, ver parse_particula_range) o empaque_kg en los pocos casos
# donde una ficha publica mas de un peso de saco para el mismo producto
# (ej. Nicovita Origin, "10,20" -- ahi pd.to_numeric() simplemente no puede
# convertir y queda vacio, no se fuerza un valor). Usado por
# pipeline.write_xlsx() para que esas columnas salgan con tipo numerico
# real en el .xlsx en vez de texto -- así Excel no tiene que adivinar el
# separador decimal al abrir el archivo, que es lo que hace que un valor
# como "0.9" se lea como 9 bajo configuracion regional en espanol (punto
# interpretado como separador de miles, hallazgo del usuario 2026-09-03).
NUMERIC_COLUMNS = ["particula_min_mm", "particula_max_mm", "empaque_kg", "proteina_pct"]

_PROTEINA_NUM_RE = re.compile(r"\d+(?:[.,]\d+)?")


def enlace_web(valor) -> str | None:
    """Conserva el enlace de origen; una nota como 'revision manual' no es URL."""
    if not isinstance(valor, str):
        return None
    texto = valor.strip()
    if any(c.isspace() for c in texto):
        return None
    try:
        url = urlsplit(texto)
        return texto if url.scheme in {"http", "https"} and url.hostname else None
    except ValueError:
        return None


def normalize_proteina(valor) -> float | None:
    """proteina_pct como porcentaje decimal (37.5, no 0.375 ni "37,5").
    Vacio si no hay un unico numero o si queda fuera de (1, 100]: un 0.375
    no se convierte a 37.5 (no se infiere que era una fraccion). R3.7."""
    if valor is None or isinstance(valor, bool):
        return None
    if isinstance(valor, (int, float)):
        num = float(valor)
    else:
        nums = _PROTEINA_NUM_RE.findall(str(valor))
        if len(nums) != 1:
            return None
        num = float(nums[0].replace(",", "."))
    return num if 1 < num <= 100 else None

# Valores normalizados validos para la columna "etapa_competidor" (docs/historico/PLAN.md § 3).
# "salud" YA NO es uno de ellos (ver nota abajo, 2026-09-02) -- se dejo aca
# comentado por si algun caller viejo lo referencia, pero normalize_etapa()
# no lo devuelve mas.
ETAPA_VALUES = {
    "larva",
    "precria",
    "post_transferencia",
    "engorde",
    "reproductores",
}

# Reglas de normalizacion: (regex sobre texto en minusculas -> etapa normalizada).
# Se evalua en orden; la primera regla que matchea gana. Ya NO incluye una
# regla "salud" (ver "es_producto_de_salud" en SCHEMA_COLUMNS, 2026-09-02): un
# producto con funcion terapeutica (ej. tratamiento anti-Vibrio) no tiene
# una etapa de ciclo de vida propia, puede cubrir cualquier rango de tamano
# -- forzarlo a "salud" en esta columna descartaba la etapa real que el
# texto tambien pudiera describir (hallazgo del usuario, ver docs/historico/MEMORY.md).
_ETAPA_RULES: list[tuple[re.Pattern, str]] = [
    (re.compile(r"post[\s\-_]?transfer|transferencia|transici[oó]n|alevinaje"), "post_transferencia"),
    (re.compile(r"larva|hatchery|mysis|\bpl\b|post[\s\-_]?larval"), "larva"),
    (re.compile(r"precr[ií]a|precria|starter|nursery|iniciador|\binicio\b"), "precria"),
    (re.compile(r"reproductor|broodstock|maduraci[oó]n"), "reproductores"),
    (re.compile(r"engorde|grow[\s\-_]?out|finalizador|finish|crecimiento"), "engorde"),
]


def normalize_etapa(raw_text: str | None) -> str | None:
    """Normaliza un texto libre de etapa (nombre de producto, categoria, etc.)
    a uno de los valores de ETAPA_VALUES. Devuelve None si no hay match
    (no se debe inventar una etapa que el texto no sugiere)."""
    if not raw_text:
        return None
    text = raw_text.strip().lower()
    for pattern, etapa in _ETAPA_RULES:
        if pattern.search(text):
            return etapa
    return None


# Booleanos de etapa para Power BI (tech-stack.md). R3.5 es un paso puente:
# se derivan de etapa_competidor (una sola etapa por fila); R4 hace que cada
# parser marque todas las que declara la fuente (detectar_etapas).
ETAPA_COLUMNS = [
    "etapa_reproductores",
    "etapa_larva",
    "etapa_post_larva",
    "etapa_precria",
    "etapa_post_transferencia",
    "etapa_engorde",
]


def columnas_etapa(etapas: set[str]) -> dict[str, bool | None]:
    """Las etapas del set en True y las demas en False. Set vacio: todas
    vacias (la fuente no dijo nada, no se infiere)."""
    if not etapas:
        return {col: None for col in ETAPA_COLUMNS}
    return {col: col.removeprefix("etapa_") in etapas for col in ETAPA_COLUMNS}


def etapas_desde_competidor(etapa: str | None) -> dict[str, bool | None]:
    """La etapa conocida en True y las otras en False (decision del usuario
    2026-10-29). Sin etapa (o una que no esta en ETAPA_VALUES), todas vacias."""
    return columnas_etapa({etapa} if etapa in ETAPA_VALUES else set())


# R4.1: etapas que marca detectar_etapas, en el orden del ciclo de cultivo.
# post_larva es la fase intermedia entre larva y precria (decision del
# usuario 2026-10-29); reproductores queda fuera del ciclo.
ETAPAS = ("reproductores", "larva", "post_larva", "precria", "post_transferencia", "engorde")
_CICLO = ETAPAS[1:]

# Solo terminos de etapa explicitos: "crecimiento" e "inicio" se usan como
# palabras genericas en las fichas ("favorece el crecimiento") y no cuentan.
_DETECTAR_RULES: list[tuple[re.Pattern, str]] = [
    (re.compile(r"reproductor|broodstock|maduraci[oó]n"), "reproductores"),
    (re.compile(r"(?<!post)(?<!post )(?<!post-)(?<!post_)larv\w*|hatchery|mysis|zoea|nauplio"), "larva"),
    (re.compile(r"post[\s\-_]?larva|\bpl\b|\bpl\s?\d+\b"), "post_larva"),
    (re.compile(r"precr[ií]a|nursery|starter|iniciador"), "precria"),
    # "transferencia" suelta es el traslado al final de la precria ("en
    # sistemas de transferencia"), no la etapa que le sigue (R4.2).
    # "Preengorda" (Mexico, El Pedregal): fase entre precria y engorda = Pre Grower
    # (decision del usuario 2026-11-09, R7.5).
    (re.compile(r"post[\s\-_]?transfer|transici[oó]n|alevinaje|pre[\s\-]?engorda"), "post_transferencia"),
    (re.compile(r"(?<!pre)(?<!pre-)(?<!pre )engorda|engorde|grow[\s\-_]?out|finalizador|finish|(?:tama[nñ]o|talla) de mercado"
                r"|talla comercial|(?<=\ba )mercado|(?<=hasta )mercado|(?<=hasta el )mercado"
                r"|(?:tama[nñ]o|talla|peso) de cosecha|(?<=hasta )cosecha|(?<=hasta la )cosecha"), "engorde"),
]
# Conector de rango entre dos etapas: "X hasta Y", "X hacia Y", "X a Y".
_RANGO = re.compile(r"\b(?:hasta|hacia|a)\b")


def detectar_etapas(texto: str | None) -> set[str]:
    """Todas las etapas explicitas del texto (valores de ETAPAS). Un rango
    entre dos etapas del ciclo marca tambien las intermedias: "post larva
    hasta tamano de mercado" (Nicovita Terap) -> post_larva, precria,
    post_transferencia y engorde. Sin termino explicito, set vacio."""
    if not texto:
        return set()
    text = texto.strip().lower()
    hallazgos = sorted(
        (m.start(), m.end(), etapa)
        for pattern, etapa in _DETECTAR_RULES
        for m in pattern.finditer(text)
    )
    # En una dieta de maduracion, "nauplios" es lo que producen los
    # reproductores, no la etapa alimentada (Revision Opus, Ez-mate/Redi-mate).
    if any(etapa == "reproductores" for _, _, etapa in hallazgos):
        hallazgos = [h for h in hallazgos if not text.startswith("nauplio", h[0])]
    etapas = {etapa for _, _, etapa in hallazgos}
    for (_, fin, a), (inicio, _, b) in zip(hallazgos, hallazgos[1:]):
        if a in _CICLO and b in _CICLO and _RANGO.search(text[fin:inicio]):
            i, j = sorted((_CICLO.index(a), _CICLO.index(b)))
            etapas.update(_CICLO[i:j + 1])
    return etapas


def etapa_matches(raw_text: str | None) -> set[str]:
    """Como normalize_etapa, pero devuelve TODAS las etapas distintas que
    matchean el texto en vez de solo la primera. Uso: detectar cuando una
    fuente mezcla senales de mas de una etapa a la vez en el mismo texto,
    en vez de asumir que la primera regla que matcheo es la correcta --
    ej. Agrizon (src/parsers/agrizon.py) tagea un mismo SKU de Exia Prime
    1.2mm con "engorde" Y "Iniciadores" (categorias de merchandising) al
    mismo tiempo; con normalize_etapa() sola, el orden de _ETAPA_RULES
    decidiria arbitrariamente cual gana. Con esta funcion el caller puede
    chequear len(...) == 1 antes de confiar en el resultado."""
    if not raw_text:
        return set()
    text = raw_text.strip().lower()
    return {etapa for pattern, etapa in _ETAPA_RULES if pattern.search(text)}


# tipo_presentacion es la tecnologia de fabricacion del pellet (Extruido vs
# Pelletizado), no el material del empaque -- confirmado con el usuario
# 2026-09-01 tras notar que Aquaxcel (Extruido/Pelletizado) y Nicovita/HAID
# (antes: "Saco de polipropileno...") llenaban la misma columna con dos
# conceptos distintos e incomparables.
#
# Ampliada 2026-09-07 (division Larvicultura de Agripac, ver
# src/parsers/agripac.py) con 3 valores mas alla de la dicotomia original:
# "Polvo" (Artemia Cysts), "Microparticulado" (Mpex) y "Liquido" (Royal
# Pepper Protein) -- a pedido explicito del usuario, que prefirio agregarlos
# como categorias propias en vez de dejarlos en None (criterio usado antes
# para "Polvo" de Feedpac Premium y "Microgranulado" de Agrizon). Efecto
# retroactivo esperado: los productos Agripac que YA traian "Polvo" en su
# pestana "Tipo" (ej. "35% Premium Micropellet Agua Dulce") dejan de quedar
# en None y ahora muestran "Polvo".
_TECNOLOGIA_RE = re.compile(r"extrui|extrus|extrud|pel{1,2}etiz|\bpolvo\b|particulad|l[ií]quid", re.I)

# Valores validos que puede devolver detect_tecnologia() (o vacio). No existia
# como constante propia antes de merge_human.py (2026-09-15) -- cada valor
# vivia solo implicito en el codigo de detect_tecnologia() -- se centraliza
# aca para que un validador externo (ej. de un archivo llenado a mano) pueda
# chequear contra la misma lista sin duplicarla.
TIPO_PRESENTACION_VALUES = {"Extruido", "Pelletizado", "Polvo", "Microparticulado", "Líquido"}

# Lista oficial del Excel de Power BI (specs/tech-stack.md, decision
# 2026-10-28). Los parsers la usan desde R3.3; TIPO_PRESENTACION_VALUES queda
# solo para merge_human/GUI (el usuario planea reemplazar merge_human).
TIPO_PRESENTACION_OFICIAL = {
    "Extruido", "Granulado", "Líquido", "Microencapsulado", "Microextruido",
    "Microgranulado", "Microparticulado", "Nauplios de artemia", "Otro", "Pellet", "Polvo",
    "Quistes de artemia", "Suspensión",
    # R18.3 (usuario 2026-12-03): valores publicados por Yorba, ARY, Azteca,
    # Megasupply y Nicovita Ecuador.
    "Micropellet", "Migaja", "Microesferizado", "Hojuela",
}


def _clave_presentacion(text: str) -> str:
    sin_tildes = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return " ".join(sin_tildes.lower().split())


_PRESENTACION_POR_CLAVE = {_clave_presentacion(v): v for v in TIPO_PRESENTACION_OFICIAL}
_PRESENTACION_POR_CLAVE.update({
    "pelletizado": "Pellet",
    "pelletizada": "Pellet",
    "peletizado": "Pellet",
    "peletizada": "Pellet",
    # Grafias reales de la pestana "Tipo" de Agripac (R3.3)
    "micro particulado": "Microparticulado",
    "liquidos": "Líquido",
    # Fila "Forma" de las tablas de Epicore en ProAqua (R7.9)
    "liquida": "Líquido",
    "granular": "Granulado",
})


def normalize_presentacion(text: str | None) -> str | None:
    """Lleva un tipo_presentacion a la grafia oficial (TIPO_PRESENTACION_OFICIAL),
    sin importar mayusculas, tildes ni espacios; "Pelletizado" -> "Pellet".
    Un valor desconocido NO es error: se devuelve tal cual (sin espacios en
    los extremos) para que R3.4 lo avise, en vez de forzarlo a "Otro"."""
    if not text or not text.strip():
        return None
    return _PRESENTACION_POR_CLAVE.get(_clave_presentacion(text), text.strip())


PRESENTACION_NUEVA_COLUMNS = ["pais", "empresa", "producto", "valor", "url"]


def presentaciones_nuevas(master: "pd.DataFrame") -> "pd.DataFrame":
    """Filas del master cuyo tipo_presentacion no esta en la lista oficial
    (R3.4). No son error: se avisan para que el usuario decida si el valor
    entra a la lista. Los vacios no se avisan."""
    tipo = master["tipo_presentacion"]
    nuevas = master[tipo.notna() & (tipo.astype(str).str.strip() != "")
                    & ~tipo.isin(TIPO_PRESENTACION_OFICIAL)]
    return nuevas.rename(columns={"nombre_producto": "producto", "tipo_presentacion": "valor",
                                  "fuente_url": "url"})[PRESENTACION_NUEVA_COLUMNS].reset_index(drop=True)


def detect_tecnologia(text: str | None) -> str | None:
    """Detecta si el texto describe el producto como Extruido o Pelletizado.
    Usa la PRIMERA mencion en el texto: en las fichas HAID el encabezado
    (ej. "ALIMENTO BALANCEADO PELLETIZADO PARA CAMARON") precede a la
    descripcion, lo que resuelve el caso "Speed Pellet" -- su encabezado
    dice pelletizado pero el parrafo de descripcion dice, por error de la
    propia ficha, "elaborado por proceso de extruido" (docs/historico/MEMORY.md). Devuelve
    None si no se menciona ninguna de las dos -- no se asume una por
    defecto ni se infiere de otros campos.

    Ampliado 2026-09-03 (fuente Agrizon, ver src/parsers/agrizon.py) para
    cubrir tambien ingles y variantes que el regex original (solo
    "extrui"/"pelletiza", espanol) no reconocia: "Extrusado" (tag de
    Larviva) y "Pelletized"/"Extruded" (titulos de producto en ingles).
    Se recorta cada raiz a su prefijo comun (p.ej. "extrus" en vez de
    "extrusa") para que matchee ambos idiomas con una sola alternativa.

    Ampliado 2026-09-07 con "Polvo"/"Microparticulado"/"Liquido" (ver nota
    junto a `_TECNOLOGIA_RE`) -- "Microextruido" (MeM, Larvicultura) ya
    resolvia solo a "Extruido" desde antes, porque contiene "extrui" como
    substring, asi que no necesito una regla aparte para el."""
    if not text:
        return None
    m = _TECNOLOGIA_RE.search(text)
    if not m:
        return None
    token = m.group(0).lower()
    if token.startswith(("extrui", "extrus", "extrud")):
        return "Extruido"
    if token.startswith("pel"):
        return "Pellet"
    if token == "polvo":
        return "Polvo"
    if token.startswith("particulad"):
        return "Microparticulado"
    return "Líquido"


def _es_pellet(tipo_presentacion: str | None) -> bool:
    """Umbral de Grower de pellet: acepta la grafia oficial ("Pellet") y la
    vieja ("Pelletizado", todavia posible en el archivo humano)."""
    return normalize_presentacion(tipo_presentacion) == "Pellet"


_TAMANO_NUM_RE = re.compile(r"\d+(?:\.\d+)?")


def etapa_from_tamano(tamano_pellet_mm: str | None, tipo_presentacion: str | None) -> str | None:
    """Fallback de etapa a partir de tamano de particula, usando las bandas
    de negocio que dio el usuario (no publicadas por ningun competidor,
    criterio propio): Nursery hasta 1.6mm (se mapea a 'precria', que ya
    incluye 'nursery' como sinonimo en _ETAPA_RULES) y Grower desde 1.8mm
    en Pelletizado o 1.9mm en Extruido (se mapea a 'engorde'). Solo se usa
    como ultimo recurso, cuando normalize_etapa()/la descripcion del
    producto no resolvieron nada (ver parsers/nicovita.py) -- por ejemplo
    Nicovita Classic/Katal base, cuya ficha cubre post-larva a mercado
    completo y no distingue etapa por texto.
    Devuelve None (no fuerza un valor) para: tamano_pellet_mm vacio o sin
    numero reconocible; exactamente 1.6mm, porque la propia definicion lo
    da como techo de Nursery Y como tamano tipico de Pre Grower a la vez
    (no hay Pre Grower en el esquema actual, y elegir uno de los dos series
    inventar dato); el hueco entre 1.6 y el arranque de Grower; y cualquier
    tamano >= 1.8/1.9 si no se conoce tipo_presentacion, porque el umbral
    de Grower depende de cual sea."""
    if not tamano_pellet_mm:
        return None
    m = _TAMANO_NUM_RE.search(tamano_pellet_mm)
    if not m:
        return None
    size = float(m.group(0))
    if size < 1.6:
        return "precria"
    if size == 1.6:
        return None
    if _es_pellet(tipo_presentacion) and size >= 1.8:
        return "engorde"
    if tipo_presentacion == "Extruido" and size >= 1.9:
        return "engorde"
    return None


# Los 4 valores del negocio para el reporte de competencia (mensaje de la
# jefa del usuario, 2026-09-02) -- distintos de ETAPA_VALUES, que se disenaron
# antes de tener ese mensaje y por eso no calzan 1 a 1 con estos 4 terminos.
ETAPA_SKT_VALUES = {"Hatchery", "Nursery", "Pre Grower", "Grower"}


# Respaldo de etapa_skt cuando no hay tamano (decision del usuario
# 2026-10-29). "reproductores" no entra en las 4 casillas: queda vacio.
_ETAPA_SKT_RESPALDO = {
    "larva": "Hatchery",
    "post_larva": "Nursery",
    "precria": "Nursery",
    "post_transferencia": "Pre Grower",
    "engorde": "Grower",
}


def etapa_skt_from_row(
    etapas: set[str] | None,
    tamano_pellet_mm: str | None,
    es_larvicultura: bool = False,
) -> str | None:
    """Clasifica el producto en las 4 etapas de Skretting (Hatchery/Nursery/
    Pre Grower/Grower), columna aparte de las `etapa_*` porque no comparten
    vocabulario. Regla en tech-stack.md (R3.6, R4.10):

    - Si la etapa mas temprana del ciclo que marca el producto es `larva`,
      o si es de la division Larvicultura de Agripac (`es_larvicultura`), es
      Hatchery aunque tenga tamano: la jefa la define por tipo de producto,
      no por banda de mm. Un rango que empieza en larva cuenta como larva,
      igual que "en un rango manda el minimo" (R4.10, pendiente de confirmar).
    - Por tamano (en un rango manda el minimo): < 1.6mm Nursery, 1.6mm Pre
      Grower, > 1.6mm Grower, sin distinguir pellet de extruido.
    - Sin tamano reconocible: respaldo por la etapa mas temprana del ciclo
      que marque el producto (`_ETAPA_SKT_RESPALDO`); si tampoco hay, vacio.
      (Antes era la etapa_competidor; sin ella, R4.10.)"""
    etapas = set(etapas or ())
    primera = next((e for e in _CICLO if e in etapas), None)
    if es_larvicultura or primera == "larva":
        return "Hatchery"
    pmin, pmax = parse_particula_range(tamano_pellet_mm)
    if pmin is None:
        for etapa in _CICLO:
            if etapa in etapas and etapa in _ETAPA_SKT_RESPALDO:
                return _ETAPA_SKT_RESPALDO[etapa]
        return None
    size = min(pmin, pmax)
    if size < 1.6:
        return "Nursery"
    if size == 1.6:
        return "Pre Grower"
    return "Grower"


_TAMANO_RANGE_RE = re.compile(r"(\d+(?:\.\d+)?)\s*-\s*(\d+(?:\.\d+)?)")


def parse_particula_range(tamano_pellet_mm: str | None) -> tuple[float | None, float | None]:
    """Convierte tamano_pellet_mm (texto, a veces un rango como "0.5-1.0")
    en un par numerico (particula_min_mm, particula_max_mm), para poder
    promediar/filtrar/graficar por tamano de particula entre empresas --
    algo que la columna de texto no permite tal cual (hallazgo del usuario,
    2026-09-03). Si el texto es un rango, devuelve sus dos extremos; si es
    un solo numero (el caso mas comun), devuelve ese mismo valor en min y
    max -- no hay rango real que partir, y dejar uno de los dos en None
    haria imposible promediar esa fila junto con las que si son rango.
    Devuelve (None, None) si no hay ningun numero reconocible, sin inventar
    un valor que el dato no tiene."""
    if not tamano_pellet_mm:
        return None, None
    # "<0.05" (Prilabsa, R7.7): solo hay maximo publicado; el minimo no se inventa.
    m = re.fullmatch(r"\s*<\s*(\d+(?:\.\d+)?)\s*", tamano_pellet_mm)
    if m:
        return None, float(m.group(1))
    # ">0.05" (fichas de Prilabsa, R15.2): solo hay minimo publicado.
    m = re.fullmatch(r"\s*>\s*(\d+(?:\.\d+)?)\s*", tamano_pellet_mm)
    if m:
        return float(m.group(1)), None
    m = _TAMANO_RANGE_RE.search(tamano_pellet_mm)
    if m:
        return float(m.group(1)), float(m.group(2))
    m = _TAMANO_NUM_RE.search(tamano_pellet_mm)
    if not m:
        return None, None
    value = float(m.group(0))
    return value, value


# Compartido entre parsers (antes duplicado con una pequena diferencia entre
# nicovita.py y haid.py -- este ya las incluye a ambas) para que Aquaxcel
# use exactamente el mismo criterio (2026-09-02).
# "profil[aá]ctic" se agrego 2026-09-03 (hallazgo real en Agripac): su
# "Linea Profilactica" (Ultra, Ultrapro, Premium Profilactico) describe
# resistencia especifica a "bacterias, virus y parasitos" -- un reclamo
# concreto de prevencion de enfermedad, no marketing generico de "salud"
# (ver test_detect_es_producto_de_salud_false_when_text_present_without_marker,
# que a proposito deja en False una mencion suelta de "salud del camaron"
# sin ese reclamo especifico). Confirmado que ningun PDF real de Nicovita/
# HAID ya scrapeado usa esta palabra, asi que el agregado no cambia ninguna
# clasificacion existente de esas 2 empresas.
_DISEASE_MARKER = re.compile(
    r"vibrio|enfermedades?|terap[eé]utic|tratamiento|antibacterian|profil[aá]ctic", re.I
)


def detect_es_producto_de_salud(text: str | None) -> bool | None:
    """Detecta si un texto describe funcion terapeutica/de salud (ej.
    tratamiento anti-Vibrio) -- propiedad del producto independiente de la
    etapa del ciclo de vida: un producto de salud puede cubrir cualquier
    tamano/etapa (Nicovita Terap: "post larva hasta tamano de mercado para
    disminuir carga microbiana"; HAID Fitness: "camarones juveniles y
    engorde que... previene enfermedades"; Agripac Linea Profilactica:
    "resistencia a problemas de bacterias, virus y parasitos"). Devuelve
    None solo si no hay texto que revisar; si hay texto y no menciona nada
    de esto, es False con confianza -- no se deja en None solo por falta de
    mencion cuando si se leyo el texto completo."""
    if not text or not text.strip():
        return None
    return bool(_DISEASE_MARKER.search(text))


def empty_record(empresa: str) -> dict:
    """Devuelve un dict con todas las columnas del esquema en None, salvo
    'empresa'. Cada parser llena solo los campos que realmente extrajo."""
    record = {col: None for col in SCHEMA_COLUMNS}
    record["empresa"] = empresa
    return record


# --- Conflictos (RONDA2 R2.1) -------------------------------------------------
# Cuando una fuente da mas de un valor para un mismo campo no se deja la celda
# vacia: se elige con una regla fija (resolver_campo) y se deja constancia en
# data/processed/{pais}/_conflictos.csv (lo escribe pipeline.py). El esquema
# principal no cambia: los conflictos viajan en record["_conflictos"].
CONFLICTO_COLUMNS = ["pais", "empresa", "nombre_producto", "campo", "valor_elegido", "regla",
                     "candidatos", "fuente_url", "fecha_extraccion"]


def _mismo_valor(a, b) -> bool:
    try:
        return float(str(a).replace(",", ".")) == float(str(b).replace(",", "."))
    except (TypeError, ValueError):
        return str(a).strip().lower() == str(b).strip().lower()


def regla_coincidencia(candidatos):
    """Si dos o mas origenes dan el mismo valor, gana ese (el mas repetido)."""
    for valor, _ in candidatos:
        if sum(_mismo_valor(valor, otro) for otro, _ in candidatos) >= 2:
            return valor, "coincidencia"
    return None


def regla_preferir(origen: str, nombre: str | None = None):
    """Regla que toma el primer candidato cuyo origen es `origen`."""
    def regla(candidatos):
        for valor, org in candidatos:
            if org == origen:
                return valor, nombre or origen
        return None
    return regla


def resolver_campo(candidatos, reglas):
    """Elige un valor entre `candidatos` ([(valor, origen), ...]) aplicando
    `reglas` en orden; gana la primera que decide. Cada regla es una funcion
    pura `candidatos -> (valor, nombre_regla) | None`. Sin candidatos devuelve
    (None, None); si hay uno solo (o todos iguales) devuelve ese con regla
    "unico". Si ninguna regla decide: (None, "sin_regla")."""
    candidatos = [(v, o) for v, o in candidatos if v is not None and v != ""]
    if not candidatos:
        return None, None
    if all(_mismo_valor(v, candidatos[0][0]) for v, _ in candidatos):
        return candidatos[0][0], "unico"
    for regla in reglas:
        decision = regla(candidatos)
        if decision is not None:
            return decision
    return None, "sin_regla"


def registrar_conflicto(record: dict, campo: str, valor, regla: str, candidatos) -> None:
    """Anota en el record un conflicto resuelto; pipeline.py lo vuelca a
    _conflictos.csv agregando pais/empresa/nombre/fuente/fecha del record."""
    def fmt(v):
        return f"{v:g}" if isinstance(v, float) else v
    texto = " | ".join(f"{fmt(v)} ({o})" for v, o in candidatos) if not isinstance(candidatos, str) else candidatos
    record.setdefault("_conflictos", []).append(
        {"campo": campo, "valor_elegido": fmt(valor), "regla": regla, "candidatos": texto})


def conflictos_de(records: list[dict]) -> list[dict]:
    """Filas de _conflictos.csv (CONFLICTO_COLUMNS) a partir de los records."""
    filas = []
    for record in records:
        for c in record.get("_conflictos", []):
            filas.append({
                "pais": record.get("pais"), "empresa": record.get("empresa"),
                "nombre_producto": record.get("nombre_producto"), **c,
                "fuente_url": record.get("fuente_url"),
                "fecha_extraccion": record.get("fecha_extraccion"),
            })
    return filas


def regla_analisis_copiado(analisis: str | None, otros, origen_analisis: str = "analisis",
                           origen_titulo: str = "titulo"):
    """Regla "copia detectada": si el bloque de analisis (normalizado) de este
    producto es igual al de otro producto del mismo sitio y el titulo de ese
    otro tiene el valor del analisis, el analisis esta copiado: gana el titulo.
    `otros`: [(nombre, analisis_normalizado, valor_titulo), ...]."""
    def regla(candidatos):
        val_an = next((v for v, o in candidatos if o == origen_analisis), None)
        val_tit = next((v for v, o in candidatos if o == origen_titulo), None)
        if not analisis or val_an is None or val_tit is None:
            return None
        for nombre, an_otro, tit_otro in otros:
            if an_otro == analisis and tit_otro is not None and _mismo_valor(tit_otro, val_an):
                return val_tit, f"analisis_copiado_de:{nombre}"
        return None
    return regla


def reglas_titulo_vs_analisis(analisis: str | None = None, otros=()) -> list:
    """Jerarquia de RONDA2 R2.3 para cualquier empresa cuyo titulo y tabla de
    analisis se contradigan: coincidencia > analisis copiado > nombre comercial."""
    return [regla_coincidencia, regla_analisis_copiado(analisis, otros),
            regla_preferir("titulo", "nombre_comercial")]


def resolver_y_registrar(record: dict, campo: str, candidatos, reglas):
    """resolver_campo + escribe record[campo] y, si los candidatos no
    coincidian (regla != "unico"), deja el conflicto en record["_conflictos"]."""
    valor, regla = resolver_campo(candidatos, reglas)
    record[campo] = valor
    if regla not in (None, "unico"):
        registrar_conflicto(record, campo, valor, regla, candidatos)
    return valor, regla
