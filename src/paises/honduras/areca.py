"""ARECA (Vitali Alimentos, Guatemala), vendida en Honduras por la Distribuidora ARECA Honduras (Choluteca)."""
from paises.honduras import areca_parser, areca_scraper


def run() -> list[dict]:
    areca_parser.verificar_distribuidora(areca_scraper.fetch(areca_scraper.HOME))
    peletizadas = areca_parser.lineas_peletizadas(areca_scraper.fetch(areca_scraper.CATALOGO))
    rows = []
    for slug in areca_scraper.SLUGS:
        url = areca_scraper.url(slug)
        html = areca_scraper.fetch(url)
        ocr = {u: areca_scraper.fetch_ocr(u) for u in areca_parser.imagenes_tabla(html)}
        rows += areca_parser.parse_page(url, html, ocr, peletizadas)
    return rows
