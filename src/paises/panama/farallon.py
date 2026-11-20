"""Farallon Aquaculture: MateMAX en Panamá (R12.2)."""
from paises.panama import farallon_parser, farallon_scraper


def run() -> list[dict]:
    return farallon_parser.parse_page(farallon_scraper.PAGE_URL, farallon_scraper.descargar())
