"""Página única de productos de Yorba (HTML estático)."""
import requests

import netutil

URL = "https://yorbaalimentosbalanceados.com/servicios-y-productos.html"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                         "(KHTML, like Gecko) Chrome/124.0 Safari/537.36"}


def fetch(url: str, session: requests.Session | None = None) -> str:
    r = netutil.get(session or requests, url, headers=HEADERS, timeout=30)
    r.raise_for_status()
    r.encoding = "utf-8"  # <meta charset="UTF-8">; la cabecera HTTP no lo declara.
    return r.text
