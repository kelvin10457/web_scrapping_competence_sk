"""R18.3: filas propias de Skretting cargadas por el usuario."""
from pathlib import Path

import pandas as pd
import pytest

from conftest import FIXTURES

import ecuador_comercial as ec
import schema

MANUAL = FIXTURES / "ecuador_comercial" / "Skretting_manual.xlsx"
CUADRO = FIXTURES / "ecuador_comercial" / "cuadro_skretting.xlsx"
ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def filas():
    return list(ec.leer_skretting_manual(MANUAL))


def test_req1_lee_las_diez_filas_con_origen(filas):
    assert len(filas) == 10
    assert all((r["pais"], r["empresa"]) == ("ecuador", "Skretting") for r in filas)
    assert [r["_fuentes"] for r in filas[:2]] == [["manual:Skretting_manual.xlsx!2"], ["manual:Skretting_manual.xlsx!3"]]


def test_req1_rechaza_otra_empresa(tmp_path):
    import powerbi
    df = pd.read_excel(MANUAL, sheet_name="datos", dtype=object).head(1).assign(empresa="Nicovita")
    powerbi._escribir_xlsx(df.astype(object).where(df.notna(), None), tmp_path / "m.xlsx")
    with pytest.raises(ValueError, match="Skretting"):
        list(ec.leer_skretting_manual(tmp_path / "m.xlsx"))


def test_req2_normaliza_y_recalcula(filas):
    assert [r["tamano_pellet_mm"] for r in filas[:3]] == ["0.8", "1", "1.2"]
    assert filas[1]["particula_min_mm"] == 1.0
    assert [r["etapa_skt"] for r in filas] == [
        "Nursery", "Nursery", "Nursery", "Pre Grower", "Pre Grower", "Grower",
        "Nursery", "Grower", "Hatchery", "Hatchery"]
    corregidas = [n for n, r in enumerate(filas, 1)
                  if any(c["campo"] == "etapa_skt" for c in r.get("_conflictos", []))]
    assert corregidas == [5, 9, 10]


def test_req3_la_fila_del_usuario_gana_al_pasante(filas):
    todas = ec.conciliar([*filas, *ec.leer_skretting(CUADRO)])
    pellet, = [r for r in todas if (r["nombre_producto"], r["tipo_presentacion"],
                                    r["tamano_pellet_mm"], r["proteina_pct"]) == ("Optiline", "Pellet", "1.8", 35)]
    assert pellet["etapa_engorde"] is True and pellet["etapa_precria"] is False
    assert pellet["_fuentes"][0].startswith("manual:")
    assert any(c["campo"] == "etapa_precria" for c in pellet["_conflictos"])
    assert sum(r["empresa"] == "Skretting" for r in todas) == 38


def test_req4_presentaciones_nuevas_en_la_lista():
    assert {"Micropellet", "Migaja", "Microesferizado", "Hojuela"} <= schema.TIPO_PRESENTACION_OFICIAL


def test_req5_cierre_con_epicore_y_skretting_manual():
    libros = {p.stem: len(pd.read_excel(p, sheet_name="datos")) for p in (ROOT / "data/cierres/ecuador").glob("*.xlsx")}
    assert (libros["Epicore"], libros["Skretting"], sum(libros.values())) == (12, 38, 332)
