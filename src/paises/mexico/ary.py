"""ARY Agroindustrial (Cd. Obregón, Sonora): dietas de cultivo semi intensivo e intensivo."""
from paises.mexico import ary_parser, ary_scraper


def run() -> list[dict]:
    rows = []
    for slug in ary_scraper.SLUGS:
        url = ary_scraper.url(slug)
        html = ary_scraper.fetch(url)
        fichas = {u: ary_scraper.fetch_ficha(u) for u in ary_parser.enlaces_fichas(html)}
        rows += ary_parser.parse_page(url, html, fichas)
    return rows
