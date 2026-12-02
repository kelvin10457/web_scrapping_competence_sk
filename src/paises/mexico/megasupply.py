"""Mega-Supply en México: fichas del catálogo PDF 2024 de Acuaequipos (distribuidor)."""
from paises.mexico import megasupply_parser, megasupply_scraper


def run() -> list[dict]:
    pdf = megasupply_scraper.descargar(megasupply_scraper.URL)
    return megasupply_parser.parse_catalogo(megasupply_scraper.URL, megasupply_scraper.paginas(pdf))
