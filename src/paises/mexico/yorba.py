"""Yorba Alimentos Balanceados (Culiacán): migajas y micropellets para camarón."""
from paises.mexico import yorba_parser, yorba_scraper


def run() -> list[dict]:
    return yorba_parser.parse_page(yorba_scraper.URL, yorba_scraper.fetch(yorba_scraper.URL))
