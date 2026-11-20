"""Ficha comercial panameña de MateMAX (Sea Technology)."""
import requests

import netutil

PAGE_URL = "https://seatechpanama.com/matemax/"
HEADERS = {"User-Agent": "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
                         "(KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36"}


def descargar() -> str:
    with requests.Session() as session:
        r = netutil.get(session, PAGE_URL, headers=HEADERS, timeout=30)
        r.raise_for_status()
        return r.text
