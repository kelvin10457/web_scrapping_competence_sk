"""El cierre comercial sin RSU es independiente del exportador regional."""
from hashlib import sha256
from pathlib import Path
from shutil import copytree

import pandas as pd
from openpyxl import load_workbook

import powerbi

ROOT = Path(__file__).resolve().parents[1]
CIERRE = ROOT / "data/cierres/ecuador"
FILAS = {"Agripac": 58, "BioMar": 25, "Cargill": 45, "Epicore": 12, "HAID": 26, "Higashimaru": 5,
         "Mackay Marine": 12, "Megasupply": 2, "Naltech Aquatech": 9, "Nicovita": 72,
         "Skretting": 38, "Zeigler": 28}


def huellas(carpeta):
    return {p.name: sha256(p.read_bytes()).hexdigest() for p in carpeta.iterdir()}


def test_cierre_aprobado_conserva_identidad_y_contrato():
    assert {f.name for f in CIERRE.iterdir()} == {f"{marca}.xlsx" for marca in FILAS}
    origenes = pd.read_csv(CIERRE.parent / "evidencia_ecuador/origenes.csv")
    assert origenes.origen.str.match(r"^(pasante:(REPORTE DE COMPETENCIA|Cuadro competidores Tabla)!\d+$|manual:Skretting_manual\.xlsx!\d+$|web:\w+\.csv:\d+ https?://)").all()
    esperado = set()
    for marca, total in FILAS.items():
        wb = load_workbook(CIERRE / f"{marca}.xlsx", read_only=True)
        try:
            filas = iter(wb["datos"].values)
            assert list(next(filas)) == powerbi.POWERBI_COLUMNS
            datos = list(filas)
            assert len(datos) == total
            assert all(fila[:2] == ("ecuador", marca) for fila in datos)
            esperado.update((f"{marca}.xlsx", n, fila[2]) for n, fila in enumerate(datos, 2))
        finally:
            wb.close()
    assert esperado == set(origenes.iloc[:, :3].itertuples(index=False, name=None))


def test_publicar_y_limpiar_otros_paises_respeta_el_cierre(tmp_path):
    datos = tmp_path / "data"
    cierre = copytree(CIERRE, datos / "cierres/ecuador")
    antes = huellas(cierre)
    salida = datos / "powerbi"
    viejo = salida / "panama/Obsoleto.xlsx"
    viejo.parent.mkdir(parents=True)
    viejo.touch()
    for pais, fuente, marca in (("honduras", "nicovita", "Nicovita"),
                                 ("panama", "nasafeed", "NasaFeed")):
        master = pd.read_csv(ROOT / f"data/processed/{pais}/{fuente}.csv", dtype=str)
        escritos = powerbi.escribir_todo(master, salida, human_path=None)
        assert salida / pais / f"{marca}.xlsx" in escritos
        assert not viejo.exists()
        assert huellas(cierre) == antes
