"""Epicore (Epicore Ecuador S.A., Guayaquil): dietas de hatchery (R17.5)."""
from paises.ecuador import epicore_parser, epicore_scraper


def run() -> list[dict]:
    home = epicore_scraper.fetch(epicore_scraper.HOME)
    epicore_parser.verificar_oficina(home)
    rows = []
    for url in epicore_parser.fichas_alimento(home):
        rows += epicore_parser.parse_ficha(url, epicore_scraper.fetch_ficha(url))
    return rows
