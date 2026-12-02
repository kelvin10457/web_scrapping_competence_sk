"""Nicovita Peru: catalogo de nicovita.com/?pais=peru (R15.1)."""
from __future__ import annotations

from paises._compartido import nicovita

PAIS = "peru"


def run() -> list[dict]:
    return nicovita.run(pais_slug=PAIS)
