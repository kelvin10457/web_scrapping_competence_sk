"""R5.3: contrato de los Excel de Power BI (data/powerbi/<pais>/<empresa>.xlsx).

Los contratos de 16 y 17 columnas se anexan por nombre en el informe regional."""
from pathlib import Path

import pandas as pd
import pytest
from openpyxl import load_workbook

import powerbi

ROOT = Path(__file__).resolve().parent.parent
ARCHIVOS = sorted((ROOT / "data" / "powerbi").glob("*/*.xlsx"))
ACTUALIZABLES = {"honduras", "mexico", "nicaragua", "panama", "peru"}


@pytest.mark.skipif(not ARCHIVOS, reason="aún no se generaron los Excel de Power BI")
def test_todos_los_excel_tienen_las_mismas_columnas_en_el_mismo_orden():
    for archivo in ARCHIVOS:
        ws = load_workbook(archivo, read_only=True).active
        encabezado = list(next(ws.iter_rows(values_only=True)))
        extras = ["fuente_url"] if archivo.parent.name in ACTUALIZABLES else []
        assert encabezado == powerbi.POWERBI_COLUMNS + extras, archivo.name


@pytest.mark.skipif(not ARCHIVOS, reason="aún no se generaron los Excel de Power BI")
def test_cada_columna_tiene_un_solo_tipo_de_celda_en_todos_los_excel():
    tipos_por_columna: dict[str, set[str]] = {c: set() for c in powerbi.POWERBI_COLUMNS + ["fuente_url"]}
    for archivo in ARCHIVOS:
        filas = list(load_workbook(archivo, read_only=True).active.iter_rows(values_only=True))
        for fila in filas[1:]:
            for col, valor in zip(filas[0], fila):
                if valor is None:
                    continue
                if col == "fuente_url":
                    assert isinstance(valor, str) and valor.lower().startswith(("http://", "https://"))
                tipos_por_columna[col].add("booleano" if isinstance(valor, bool) else
                                           "numero" if isinstance(valor, (int, float)) else "texto")
    for col, tipos in tipos_por_columna.items():
        assert len(tipos) <= 1, f"{col}: {tipos}"
        if col in powerbi.BOOLEAN_COLUMNS:
            assert tipos <= {"booleano"}, col
        if col in powerbi.DECIMAL_COLUMNS:
            assert tipos <= {"numero"}, col
        if col in powerbi.TEXT_COLUMNS:
            assert tipos <= {"texto"}, col


def test_anexo_regional_por_nombre_con_el_cierre_real():
    def leer(archivos):
        return pd.concat([pd.read_excel(p, sheet_name="datos", dtype=object) for p in archivos],
                         ignore_index=True)

    cierre = leer(sorted((ROOT / "data/cierres/ecuador").glob("*.xlsx")))
    otros = leer([p for p in ARCHIVOS if p.parent.name in ACTUALIZABLES])
    regional = pd.concat([cierre, otros], ignore_index=True)
    assert list(regional) == powerbi.POWERBI_COLUMNS + ["fuente_url"]
    ec = regional.pais == "ecuador"
    assert ec.sum() == len(cierre) == 332  # R18.1: +29 Skretting, +12 Epicore; R18.3: +9 Skretting
    assert regional.loc[ec, "fuente_url"].isna().all()
    pd.testing.assert_frame_equal(regional.loc[~ec].reset_index(drop=True), otros)
