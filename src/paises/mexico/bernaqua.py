"""Línea de criadero Bernaqua de ADM/Malta Texo México."""
from paises.mexico import bernaqua_parser, bernaqua_scraper


def run() -> list[dict]:
    return [row for item in bernaqua_scraper.scrape_all()
            for row in bernaqua_parser.parse_product(**item)]
