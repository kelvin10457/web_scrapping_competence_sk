"""Nutrimentos Acuícolas Azteca (Jalisco): tres alimentos para camarón."""
from paises.mexico import azteca_parser, azteca_scraper


def run() -> list[dict]:
    return azteca_parser.parse_page(azteca_scraper.URL, azteca_scraper.fetch(azteca_scraper.URL))
