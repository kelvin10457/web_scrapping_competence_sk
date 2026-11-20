"""R12.1: el cierre que consume Power BI es independiente del exportador."""
from hashlib import sha256
from pathlib import Path
from shutil import copytree

import pandas as pd
from openpyxl import load_workbook

import powerbi

ROOT = Path(__file__).resolve().parents[1]
CIERRE = ROOT / "data/cierres/ecuador"
MANIFIESTO = ROOT / "specs/features/R12.1-cierre-ecuador/ecuador.sha256"
FILAS = {"Agripac": 95, "BioMar": 133, "Cargill": 99, "HAID": 88,
         "Nicovita": 104, "Skretting": 147}


def huellas(carpeta):
    return {p.name: sha256(p.read_bytes()).hexdigest() for p in carpeta.iterdir()}


def test_cierre_aprobado_conserva_identidad_y_contrato():
    esperado = {}
    for linea in MANIFIESTO.read_text().splitlines():
        digest, nombre = linea.split()
        esperado[nombre] = digest
    assert set(esperado) == {f"{marca}.xlsx" for marca in FILAS}
    assert huellas(CIERRE) == esperado
    for marca, total in FILAS.items():
        wb = load_workbook(CIERRE / f"{marca}.xlsx", read_only=True)
        try:
            filas = iter(wb["datos"].values)
            assert list(next(filas)) == powerbi.POWERBI_COLUMNS
            datos = list(filas)
            assert len(datos) == total
            assert all(fila[:2] == ("ecuador", marca) for fila in datos)
        finally:
            wb.close()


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
