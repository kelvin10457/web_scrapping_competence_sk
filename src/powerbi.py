"""Excel por país y empresa para Power BI: data/powerbi/<pais>/<empresa>.xlsx.

Contrato (specs/tech-stack.md): 16 columnas comunes y fuente_url en los cuatro
países actualizables. Los valores vienen del master ya
normalizado. Las filas cargadas a mano (competencia_human.xlsx) se suman a su
país y empresa (R5.2).
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

import schema

ROOT = Path(__file__).resolve().parent.parent
POWERBI_DIR = ROOT / "data" / "powerbi"
HUMAN_PATH = ROOT / "data" / "competencia_human.xlsx"

BOOLEAN_COLUMNS = [
    "es_producto_de_salud",
    "etapa_reproductores",
    "etapa_larva",
    "etapa_post_larva",
    "etapa_precria",
    "etapa_post_transferencia",
    "etapa_engorde",
]
DECIMAL_COLUMNS = ["particula_min_mm", "particula_max_mm", "proteina_pct"]

POWERBI_COLUMNS = [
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
    "proteina_pct",
]
PAISES_CON_FUENTE = {"honduras", "mexico", "nicaragua", "panama", "peru"}
COLUMNAS_CON_FUENTE = POWERBI_COLUMNS + ["fuente_url"]
TEXT_COLUMNS = [c for c in COLUMNAS_CON_FUENTE if c not in BOOLEAN_COLUMNS + DECIMAL_COLUMNS]

_TRUE = {"true", "1", "1.0", "si", "sí", "yes"}
_FALSE = {"false", "0", "0.0", "no"}


def _vacio(valor) -> bool:
    if valor is None:
        return True
    if isinstance(valor, float) and pd.isna(valor):
        return True
    return isinstance(valor, str) and valor.strip() == ""


AVISOS: list[str] = []  # valores no vacíos que no se pudieron tipar (se vacían y se avisan)


def _bool(valor):
    if _vacio(valor):
        return None
    if isinstance(valor, bool):
        return valor
    if isinstance(valor, (int, float)):
        return bool(valor)
    texto = str(valor).strip().lower()
    if texto in _TRUE:
        return True
    if texto in _FALSE:
        return False
    AVISOS.append(f"booleano no reconocido: {valor!r}")
    return None


def _decimal(valor):
    if _vacio(valor):
        return None
    if isinstance(valor, (int, float)):
        return float(valor)
    try:
        return float(str(valor).strip().replace(",", "."))
    except ValueError:
        AVISOS.append(f"decimal no convertible: {valor!r}")
        return None


def _texto(valor):
    if _vacio(valor):
        return None
    if isinstance(valor, float) and valor.is_integer():
        return str(int(valor))
    return str(valor).strip()


def a_contrato(df: pd.DataFrame) -> pd.DataFrame:
    """Tipa las columnas del anexo regional. Vacío queda vacío (None)."""
    salida = pd.DataFrame(index=df.index)
    for col in COLUMNAS_CON_FUENTE:
        if col in df.columns:
            serie = df[col]
        else:
            serie = pd.Series([None] * len(df), index=df.index)
        if col in BOOLEAN_COLUMNS:
            salida[col] = serie.map(_bool).astype(object)
        elif col in DECIMAL_COLUMNS:
            salida[col] = serie.map(_decimal).astype(object)
        elif col == "fuente_url":
            salida[col] = serie.map(schema.enlace_web).astype(object)
        else:
            salida[col] = serie.map(_texto).astype(object)
    return salida


def filas_humanas(path: Path | None = HUMAN_PATH) -> pd.DataFrame:
    """Filas de competencia_human.xlsx en el esquema de Power BI (R5.2).

    Sin columna `pais` (o celda vacía) se asume ecuador, igual que
    merge_human._with_default_pais (PLAN_REGIONAL 2.5). Las etapa_* son las
    booleanas del archivo (R4.10; etapa_competidor se ignora); etapa_skt y las
    particulas se derivan como en pipeline.write_csv."""
    if path is None or not Path(path).exists():
        return pd.DataFrame(columns=POWERBI_COLUMNS)
    df = pd.read_excel(path, dtype=object)
    if "pais" not in df.columns:
        df["pais"] = "ecuador"
    df["pais"] = [("ecuador" if _vacio(p) else p) for p in df["pais"]]
    filas = []
    for _, fila in df.iterrows():
        rec = {c: fila.get(c) for c in df.columns}
        # R4.10: etapa_skt sale de las etapa_* booleanas; etapa_competidor (legado) se ignora.
        etapas = {c.removeprefix("etapa_") for c in BOOLEAN_COLUMNS
                  if c.startswith("etapa_") and _bool(rec.get(c)) is True}
        tamano = _texto(rec.get("tamano_pellet_mm"))
        rec["etapa_skt"] = schema.etapa_skt_from_row(etapas, tamano, False)
        rec["particula_min_mm"], rec["particula_max_mm"] = schema.parse_particula_range(tamano)
        filas.append(rec)
    return pd.DataFrame(filas)


# R18.2: la gente completa los libros publicados a mano; la validación de
# datos de Excel (modo «Detener») impide escribir valores inválidos.
FILAS_VALIDADAS = 5000
AYUDA = {
    "pais": "País donde se vende: ecuador, honduras, mexico, nicaragua, panama o peru.",
    "empresa": "Fabricante (no el distribuidor).",
    "nombre_producto": "Nombre comercial del producto, como lo publica la empresa.",
    "es_producto_de_salud": "VERDADERO si es un producto de salud o funcional; FALSO o vacío si no.",
    "etapa_skt": "Hatchery, Nursery, Pre Grower o Grower. Por tamaño mínimo: <1.6 mm Nursery, "
                 "1.6 Pre Grower, >1.6 Grower. Con etapa_larva VERDADERO: Hatchery.",
    "tamano_pellet_mm": "Tamaño en mm, con punto decimal: 0.8, o un rango: 0.5-1.0.",
    "particula_min_mm": "Tamaño mínimo en mm (número entre 0 y 30).",
    "particula_max_mm": "Tamaño máximo en mm (entre 0 y 30, mayor o igual al mínimo).",
    "tipo_presentacion": "Elegir de la lista.",
    "proteina_pct": "Proteína en %, número entre 0 y 100 (35, no 0.35).",
    "fuente_url": "URL de la fuente o cómo se conoció el producto (por ejemplo: visto en finca). "
                  "Puede quedar vacía.",
}
for _col in BOOLEAN_COLUMNS:
    AYUDA.setdefault(_col, "VERDADERO o FALSO. Vacío si la fuente no lo dice.")


def etapa_skt_valida(skt, larva: bool, particula_min) -> bool:
    """Espejo en Python de la fórmula de validación de etapa_skt (regla de
    schema.etapa_skt_from_row). Hatchery sin larva se admite: la división de
    larvicultura de Agripac es Hatchery por tipo de producto."""
    if larva:
        return skt == "Hatchery"
    if skt == "Hatchery":
        return True
    if particula_min is None:
        return skt in ("Nursery", "Pre Grower", "Grower")
    return skt == ("Nursery" if particula_min < 1.6 else "Pre Grower" if particula_min == 1.6 else "Grower")


def _validacion(col: str, letra: dict[str, str]) -> DataValidation:
    c = f"{letra[col]}2"
    if col == "pais":
        dv = DataValidation("list", formula1='"' + ",".join(sorted(schema.PAIS_VALUES)) + '"')
    elif col == "tipo_presentacion":
        dv = DataValidation("list", formula1='"' + ",".join(sorted(schema.TIPO_PRESENTACION_OFICIAL)) + '"')
    elif col in BOOLEAN_COLUMNS:
        dv = DataValidation("custom", formula1=f"ISLOGICAL({c})")
    elif col == "proteina_pct":
        dv = DataValidation("decimal", operator="between", formula1="0", formula2="100")
    elif col == "particula_min_mm":
        dv = DataValidation("decimal", operator="between", formula1="0", formula2="30")
    elif col == "particula_max_mm":
        m = f"{letra['particula_min_mm']}2"
        dv = DataValidation("custom", formula1=f'AND(ISNUMBER({c}),{c}>=0,{c}<=30,OR({m}="",{c}>={m}))')
    elif col == "tamano_pellet_mm":
        dv = DataValidation("custom", formula1=f'ISERROR(SEARCH(",",{c}))')
    elif col == "etapa_skt":
        larva, m = f"{letra['etapa_larva']}2", f"{letra['particula_min_mm']}2"
        dv = DataValidation("custom", formula1=(
            f'IF({larva}=TRUE,{c}="Hatchery",OR({c}="Hatchery",'
            f'AND({m}="",OR({c}="Nursery",{c}="Pre Grower",{c}="Grower")),'
            f'AND(ISNUMBER({m}),{c}=IF({m}<1.6,"Nursery",IF({m}=1.6,"Pre Grower","Grower")))))'))
    else:
        dv = DataValidation()
    dv.allow_blank = True
    dv.errorStyle = "stop"
    dv.showErrorMessage = dv.showInputMessage = True
    dv.errorTitle, dv.error = "Valor no válido", AYUDA.get(col, "")[:225]
    dv.promptTitle, dv.prompt = col[:32], AYUDA.get(col, col)[:255]
    dv.add(f"{letra[col]}2:{letra[col]}{FILAS_VALIDADAS}")
    return dv


def _escribir_xlsx(df: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()
    ws = wb.active
    ws.title = "datos"
    ws.append(list(df.columns))
    for fila in df.itertuples(index=False):
        ws.append([None if (v is None or (isinstance(v, float) and pd.isna(v))) else v for v in fila])
    # R18.2: formato y validación de datos; los valores no cambian.
    letra = {col: get_column_letter(i) for i, col in enumerate(df.columns, 1)}
    for celda in ws[1]:
        celda.font = Font(bold=True, color="FFFFFF")
        celda.fill = PatternFill("solid", fgColor="1F4E78")
        celda.alignment = Alignment(vertical="center")
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions
    for col in df.columns:
        largo = max([len(str(col))] + [len(str(v)) for v in df[col] if v is not None and not pd.isna(v)])
        ws.column_dimensions[letra[col]].width = min(largo + 2, 45)
        ws.add_data_validation(_validacion(col, letra))
    if "tamano_pellet_mm" in letra:
        ws.column_dimensions[letra["tamano_pellet_mm"]].number_format = "@"
    wb.save(path)


def escribir_todo(master: pd.DataFrame, out_dir: Path = POWERBI_DIR, human_path: Path | None = HUMAN_PATH) -> list[Path]:
    """Escribe out_dir/<pais>/<empresa>.xlsx para cada par del master (y de las
    filas humanas). Devuelve las rutas escritas."""
    AVISOS.clear()
    partes = [a_contrato(master)]
    humanas = filas_humanas(human_path)
    if len(humanas):
        partes.append(a_contrato(humanas))
    todo = pd.concat(partes, ignore_index=True)
    todo = todo[todo["pais"].notna() & todo["empresa"].notna()]
    for aviso in AVISOS:
        print(f"[powerbi] AVISO: {aviso} (queda vacío en el Excel)")
    escritos = []
    for (pais, empresa), grupo in todo.groupby(["pais", "empresa"], sort=True):
        ruta = Path(out_dir) / str(pais) / f"{empresa}.xlsx"
        columnas = COLUMNAS_CON_FUENTE if pais in PAISES_CON_FUENTE else POWERBI_COLUMNS
        _escribir_xlsx(grupo[columnas], ruta)
        escritos.append(ruta)
    # Un par (pais, empresa) que ya no existe no debe quedar publicado con datos viejos.
    for viejo in Path(out_dir).glob("*/*.xlsx"):
        if viejo not in escritos:
            viejo.unlink()
    return escritos
