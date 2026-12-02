"""AlgaMar (Algas Marinas S. A., sitio Kelproducts, Ensenada): Algamaron para camarón."""
from paises.mexico import algamar_parser, algamar_scraper


def run() -> list[dict]:
    return algamar_parser.parse_ficha(*algamar_scraper.descargar_ficha())
