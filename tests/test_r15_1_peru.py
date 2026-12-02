"""R15.1: Perú con el catálogo peruano de Nicovita (?pais=peru).

Fixtures reales en tests/fixtures/nicovita_peru/: listado y 11 páginas de
producto guardadas el 2026-12-01 vía r.jina.ai (nicovita.com mostraba el
captcha de Radware), más la ficha FT-NICOVITA-ORIGIN-CAMARON-PC-1.pdf. Las demás
fichas son los PDF versionados en data/raw/nicovita/."""
import os
from collections import Counter

import pytest
import requests

import fuentes
import netutil
import powerbi
import schema
from conftest import FIXTURES, ROOT
from paises._compartido import nicovita_parser, nicovita_scraper

F = FIXTURES / "nicovita_peru"
LISTADO = "https://nicovita.com/categoria/camarones/?pais=peru"
PROXY = "https://r.jina.ai/"


def _respuesta(url: str, contenido: bytes, status: int = 200) -> requests.Response:
    r = requests.Response()
    r.status_code, r.encoding, r._content, r.url = status, "utf-8", contenido, url
    return r


def _pagina(url: str) -> bytes:
    if url == LISTADO:
        return (F / "listado_peru.html").read_bytes()
    slug = url.rstrip("/").rsplit("/", 1)[1]
    return (F / f"{slug}.html").read_bytes()


def _pdf(url: str) -> bytes:
    nombre = url.rsplit("/", 1)[1]
    local = F / nombre
    return (local if local.exists() else ROOT / "data" / "raw" / "nicovita" / nombre).read_bytes()


@pytest.fixture
def sitio(tmp_path, monkeypatch):
    """nicovita.com con captcha en todo el HTML; r.jina.ai sirve las páginas
    reales; los PDF de /wp-content/uploads/ responden directo (como hoy)."""
    pedidas: list[tuple[str, dict]] = []

    def get(session, url, **kwargs):
        pedidas.append((url, kwargs.get("headers") or {}))
        if url.startswith(PROXY):
            return _respuesta(url, _pagina(url[len(PROXY):]))
        if url.endswith(".pdf"):
            return _respuesta(url, _pdf(url))
        raise netutil.BlockedError(url, "https://validate.perfdrive.com/?ssa=x", None)

    monkeypatch.setattr(netutil, "get", get)
    monkeypatch.setattr(nicovita_scraper, "HTML_CACHE_DIR", tmp_path / "html")
    monkeypatch.setattr(nicovita_scraper, "RAW_DIR", tmp_path / "pdf")
    monkeypatch.setattr(nicovita_scraper, "MANUAL_DIR", tmp_path / "manual")
    monkeypatch.setattr(nicovita_scraper, "_PDF_CACHE", {})
    return pedidas


def test_req1_peru_es_pais_con_fuente_nicovita_y_fuente_url():
    assert "peru" in schema.PAIS_VALUES
    assert fuentes.listar(pais="peru") == [("peru", "nicovita")]
    assert ("peru", "nicovita") in fuentes.listar(solo_activas=True)
    assert "peru" in powerbi.PAISES_CON_FUENTE
    spec = (ROOT / "ScraperCompetencia.spec").read_text(encoding="utf-8")
    assert "'paises.peru'" in spec and "'paises.peru.nicovita'" in spec


def test_req2_listado_real_y_alias_sin_pais_repetido():
    html = (F / "listado_peru.html").read_text(encoding="utf-8")
    urls = sorted({u.rstrip("/") + "/" for u in nicovita_scraper._PRODUCT_URL_RE.findall(html)})
    assert len(urls) == 11
    orden = nicovita_scraper.ordenar_urls(urls, "peru")
    assert orden.index("https://nicovita.com/productos/nicovita-katal-peru/") < \
        orden.index("https://nicovita.com/productos/nicovita-katal-peru-engorde-peru/")
    assert nicovita_parser.slug_from_url(
        "https://nicovita.com/productos/nicovita-katal-peru-engorde-peru/") == "katal-engorde"
    # Las URLs ya publicadas de los otros países conservan su slug.
    assert nicovita_parser.slug_from_url(
        "https://nicovita.com/productos/nicovita-classic-engorde-honduras/") == "classic-engorde"
    assert nicovita_parser.slug_from_url(
        "https://nicovita.com/productos/nicovita-origin-precria-peru/") == "origin-precria"


def test_req3_captcha_se_lee_por_r_jina_y_se_cachea(sitio):
    url = "https://nicovita.com/productos/nicovita-katal-peru/"
    html = nicovita_scraper.fetch(url)
    assert "<title>Nicovita Katal Perú » Nicovita" in html
    proxy = [(u, h) for u, h in sitio if u.startswith(PROXY)]
    assert proxy == [(PROXY + url, proxy[0][1])]
    assert proxy[0][1].get("X-Return-Format") == "html"
    assert nicovita_scraper.cache_path(url).read_bytes().decode("utf-8") == html


def test_req3_lector_sin_la_pagina_mantiene_el_bloqueo(sitio, monkeypatch):
    url = "https://nicovita.com/productos/nicovita-katal-peru/"
    radware = b"<html><head><title>Radware Captcha Page</title></head></html>"

    def get(session, u, **kwargs):
        if u.startswith(PROXY):
            return _respuesta(u, radware)
        raise netutil.BlockedError(u, "https://validate.perfdrive.com/", None)

    monkeypatch.setattr(netutil, "get", get)
    with pytest.raises(netutil.BlockedError):
        nicovita_scraper.fetch(url)

    def get_caido(session, u, **kwargs):
        if u.startswith(PROXY):
            raise requests.ConnectionError("sin red")
        raise netutil.BlockedError(u, "https://validate.perfdrive.com/", None)

    monkeypatch.setattr(netutil, "get", get_caido)
    with pytest.raises(netutil.BlockedError):
        nicovita_scraper.fetch(url)
    # Con una copia guardada (aunque sea vieja), se usa esa.
    nicovita_scraper.cache_path(url).parent.mkdir(parents=True, exist_ok=True)
    nicovita_scraper.cache_path(url).write_text("<title>copia » Nicovita</title>", encoding="utf-8")
    os.utime(nicovita_scraper.cache_path(url), (0, 0))
    assert nicovita_scraper.fetch(url) == "<title>copia » Nicovita</title>"


def test_req4_siete_dietas_peruanas_con_sus_skus(sitio):
    filas = fuentes.run_fuente("peru", "nicovita")
    por_producto = Counter(f["nombre_producto"] for f in filas)
    assert por_producto == {
        "Nicovita Classic": 9, "Nicovita Classic AD": 3, "Nicovita Katal": 5,
        "Nicovita Katal AD": 5, "Nicovita Origin": 3, "Nicovita Origin Precria": 1,
        "Nicovita Térap": 5,
    }
    assert all(f["pais"] == "peru" and f["empresa"] == "Nicovita" for f in filas)
    assert all(f["fuente_url"].startswith("https://nicovita.com/productos/nicovita-")
               and "-peru" in f["fuente_url"] for f in filas)
    katal = {f["fuente_url"] for f in filas if f["nombre_producto"] == "Nicovita Katal"}
    assert katal == {"https://nicovita.com/productos/nicovita-katal-peru/"}
    origin = [(f["proteina_pct"], f["tamano_pellet_mm"], f["tipo_presentacion"])
              for f in filas if f["nombre_producto"] == "Nicovita Origin"]
    assert origin == [(45.0, "0.3", "Extruido"), (45.0, "0.5", "Extruido"), (45.0, "0.8", "Extruido")]
    precria, = [f for f in filas if f["nombre_producto"] == "Nicovita Origin Precria"]
    assert (precria["proteina_pct"], precria["tamano_pellet_mm"]) == (40.0, "0.8")
    assert {f["es_producto_de_salud"] for f in filas if f["nombre_producto"] == "Nicovita Térap"} == {True}
    assert not any(f["es_producto_de_salud"] for f in filas if f["nombre_producto"] != "Nicovita Térap")
    # Todo el HTML vino del lector; ninguna ficha PDF pasó por él.
    assert not any(u.startswith(PROXY) and u.endswith(".pdf") for u, _ in sitio)


def test_req3_ficha_pdf_bloqueada_se_baja_de_wayback(sitio, monkeypatch):
    pdf_url = "https://nicovita.com/wp-content/uploads/2020/07/FT-NICOVITA-ORIGIN-CAMARON-PC-1.pdf"
    real = (F / "FT-NICOVITA-ORIGIN-CAMARON-PC-1.pdf").read_bytes()
    pedidas = []

    def get(session, url, **kwargs):
        pedidas.append(url)
        if url.startswith("https://web.archive.org/web/") and url.endswith("id_/" + pdf_url):
            return _respuesta(url, real)
        raise netutil.BlockedError(url, "https://validate.perfdrive.com/", None)

    monkeypatch.setattr(netutil, "get", get)
    assert nicovita_scraper.download_pdf(pdf_url) == real
    assert pedidas[0] == pdf_url and len(pedidas) == 2

    # Si la copia no es un PDF (p. ej. página de error), sigue el bloqueo.
    monkeypatch.setattr(netutil, "get", lambda s, url, **k: _respuesta(url, b"<html>404</html>")
                        if "web.archive.org" in url else (_ for _ in ()).throw(
                            netutil.BlockedError(url, "https://validate.perfdrive.com/", None)))
    with pytest.raises(netutil.BlockedError):
        nicovita_scraper.download_pdf(pdf_url)
