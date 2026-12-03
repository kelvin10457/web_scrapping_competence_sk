"""R18.2: Excel publicados con formato y validación de datos."""
from pathlib import Path

import pandas as pd
import pytest
from openpyxl import load_workbook

import powerbi
import schema

ROOT = Path(__file__).resolve().parents[1]
ECUADOR = ROOT / "data/cierres/ecuador/Skretting.xlsx"
CON_FUENTE = ROOT / "data/powerbi/mexico/Yorba.xlsx"
PUBLICADOS = sorted((ROOT / "data/cierres/ecuador").glob("*.xlsx")) + [
    p for p in (ROOT / "data/powerbi").glob("*/*.xlsx") if p.parent.name != "ecuador"]


def reescribir(origen, tmp_path):
    df = pd.read_excel(origen, sheet_name="datos", dtype=object)
    df = df.astype(object).where(df.notna(), None)
    destino = tmp_path / origen.name
    powerbi._escribir_xlsx(df, destino)
    return df, load_workbook(destino)["datos"]


def reglas(ws):
    """Columna (encabezado) -> validación que cubre su fila 2."""
    letras = {c.column_letter: c.value for c in ws[1]}
    salida = {}
    for dv in ws.data_validations.dataValidation:
        for rango in dv.sqref.ranges:
            col = rango.coord.split(":")[0].rstrip("0123456789")
            assert rango.min_row == 2 and rango.max_row == 5000
            salida[letras[col]] = dv
    return salida


def test_req1_formato_sin_cambiar_datos(tmp_path):
    df, ws = reescribir(ECUADOR, tmp_path)
    assert ws.freeze_panes == "A2"
    assert ws.auto_filter.ref.startswith("A1:")
    assert all(c.font.bold and c.fill.fgColor.rgb not in (None, "00000000") for c in ws[1])
    assert ws.column_dimensions["C"].width > 10
    datos = [list(f) for f in ws.iter_rows(min_row=2, values_only=True)]
    assert datos == df.values.tolist()


def test_req2_validaciones_en_modo_detener(tmp_path):
    _, ws = reescribir(CON_FUENTE, tmp_path)
    r = reglas(ws)
    assert all(dv.errorStyle == "stop" and dv.showErrorMessage for dv in r.values() if dv.type)
    assert r["pais"].type == "list" and "mexico" in r["pais"].formula1
    assert r["tipo_presentacion"].type == "list"
    assert set(r["tipo_presentacion"].formula1.strip('"').split(",")) == schema.TIPO_PRESENTACION_OFICIAL
    for col in powerbi.BOOLEAN_COLUMNS:
        assert r[col].type == "custom" and "ISLOGICAL" in r[col].formula1
    assert (r["proteina_pct"].type, r["proteina_pct"].formula1, r["proteina_pct"].formula2) == ("decimal", "0", "100")
    assert (r["particula_min_mm"].type, r["particula_min_mm"].formula2) == ("decimal", "30")
    assert ">=" in r["particula_max_mm"].formula1
    assert 'SEARCH(","' in r["tamano_pellet_mm"].formula1
    col_tamano = next(c.column_letter for c in ws[1] if c.value == "tamano_pellet_mm")
    assert ws.column_dimensions[col_tamano].number_format == "@"
    assert r["fuente_url"].type is None


@pytest.mark.parametrize("skt,larva,pmin,valida", [
    ("Pre Grower", False, 1.6, True),   # fila 4 del usuario
    ("Grower", False, 1.6, False),      # fila 5: 1.6 es Pre Grower
    ("Nursery", True, None, False),     # filas 9-10: con larva es Hatchery
    ("Hatchery", True, None, True),
    ("Hatchery", False, 0.5, True),     # larvicultura de Agripac
    ("Nursery", False, None, True),
])
def test_req3_regla_etapa_skt(skt, larva, pmin, valida):
    assert powerbi.etapa_skt_valida(skt, larva, pmin) is valida


def test_req3_formula_etapa_skt(tmp_path):
    _, ws = reescribir(ECUADOR, tmp_path)
    f = reglas(ws)["etapa_skt"].formula1
    assert f.startswith('IF(F2=TRUE,K2="Hatchery"') and "M2<1.6" in f and "M2=1.6" in f


def test_req4_mensajes_de_ayuda(tmp_path):
    _, ws = reescribir(CON_FUENTE, tmp_path)
    r = reglas(ws)
    assert set(r) == set(powerbi.COLUMNAS_CON_FUENTE)
    assert all(dv.showInputMessage and dv.prompt for dv in r.values())
    assert "finca" in r["fuente_url"].prompt


def test_req5_publicados_formateados_y_coherentes():
    tipos_fuera = 0
    for path in PUBLICADOS:
        ws = load_workbook(path)["datos"]
        assert ws.freeze_panes == "A2" and ws.data_validations.dataValidation, path.name
        df = pd.read_excel(path, sheet_name="datos", dtype=object)
        for _, f in df.iterrows():
            pmin = None if pd.isna(f.particula_min_mm) else float(f.particula_min_mm)
            if not pd.isna(f.etapa_skt):
                assert powerbi.etapa_skt_valida(f.etapa_skt, f.etapa_larva is True, pmin), (path.name, f.nombre_producto)
            assert "," not in str(f.tamano_pellet_mm)
            tipos_fuera += not pd.isna(f.tipo_presentacion) and f.tipo_presentacion not in schema.TIPO_PRESENTACION_OFICIAL
    assert tipos_fuera == 0  # R18.3: los 4 valores pendientes entraron a la lista
