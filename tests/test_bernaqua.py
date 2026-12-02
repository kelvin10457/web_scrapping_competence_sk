from datetime import date
from pathlib import Path

import fuentes
from paises.mexico import bernaqua_parser as parser, bernaqua_scraper as scraper


FIX = Path(__file__).parent / "fixtures" / "bernaqua_mx"
BASE = "https://www.acuacultura.com.mx/productos/"
BIO = "biospheres-alimento-zoea-mysis-pl-50-pl-300"


def parse(slug, **extra):
    return parser.parse_product(BASE + slug + "/", (FIX / f"{slug}.html").read_text(encoding="utf-8"), **extra)


def test_req1_descubre_las_nueve_fichas_mexicanas():
    urls = scraper.discover_product_urls((FIX / "listado.html").read_text(encoding="utf-8"))
    assert len(urls) == 9
    assert set(urls) == {BASE + f.stem + "/" for f in FIX.glob("*.html") if f.stem != "listado"}


def test_req2_exige_evidencia_del_producto_y_no_de_la_plantilla():
    assert not parse("artemia-cysts")  # Incluso el PDF que enlaza es el de BioSpheres.
    assert not parse("mem-nature")  # La prosa propia indica nutrición, pero no la especie.
    etiqueta = (FIX / "mem-nature-2.png").read_bytes()
    assert not parse("mem-nature", etiqueta=etiqueta + b"cambio")
    r, = parse("mem-nature", etiqueta=etiqueta)
    assert (r["etapa_larva"], r["etapa_post_larva"], r["proteina_pct"]) == (True, True, 59)


def test_req3_extrae_campos_de_cada_ficha_sin_heredar():
    for slug, prot, tipo, etapa in (
        ("mem-camaron", 56, "Microextruido", "larva"),
        ("royal-seafood", 54, "Microparticulado", "post_larva"),
        ("royal-caviar", 55, "Microencapsulado", "larva"),
        ("caviar-nature", 60, "Microencapsulado", "post_larva"),
        ("vitellus-quistes-de-artemia", 50, "Quistes de artemia", "larva"),
    ):
        r, = parse(slug)
        assert r["nombre_producto"].startswith("Bernaqua ")
        assert (r["proteina_pct"], r["tipo_presentacion"], r[f"etapa_{etapa}"]) == (prot, tipo, True)
        assert r["tamano_pellet_mm"] is None and r["empaque_kg"] is None
        assert r["fuente_url"] == BASE + slug + "/"
        assert r["fecha_extraccion"] == date.today().isoformat()


def test_req4_registro_mexico_y_recorrido_completo_sin_red(monkeypatch):
    assert fuentes.listar(empresa="bernaqua") == [("mexico", "bernaqua")]

    def html(url, session):
        slug = "listado" if url == scraper.LISTING_URL else url.rstrip("/").split("/")[-1]
        return (FIX / f"{slug}.html").read_text(encoding="utf-8")

    monkeypatch.setattr(scraper, "fetch", html)
    monkeypatch.setattr(scraper, "leer_pdf", lambda url, session: (FIX / (Path(url).stem + ".ocr.txt")).read_text(encoding="utf-8"))
    monkeypatch.setattr(scraper, "descargar", lambda url, session: (FIX / Path(url).name).read_bytes())
    rows = fuentes.run_fuente("mexico", "bernaqua")
    assert {(r["pais"], r["empresa"]) for r in rows} == {("mexico", "Bernaqua")}
    assert len(rows) == 11 and len({r["fuente_url"] for r in rows}) == 8


def test_req5_pdf_calibres_empaques_y_etapas_por_variante():
    rows = parse(BIO, pdf=(FIX / "ficha_tec_biospheres.ocr.txt").read_text(encoding="utf-8"))
    assert {(r["nombre_producto"], r["tamano_pellet_mm"], r["empaque_kg"],
             r["etapa_larva"], r["etapa_post_larva"]) for r in rows} == {
        ("Bernaqua BioSpheres Zoea", "0.02-0.06", "0.5,4", True, False),
        ("Bernaqua BioSpheres Mysis", "0.05-0.1", "0.5,4", True, False),
        ("Bernaqua BioSpheres PL 150", "0.1-0.2", "1,5", False, True),
        ("Bernaqua BioSpheres PL 300", "0.2-0.4", "1,5", False, True),
    }
    assert [c["campo"] for r in rows for c in r.get("_conflictos", [])] == ["nombre_producto"]
    r, = parse("royal-oyster", pdf=(FIX / "ficha_tec_royal_oyster.ocr.txt").read_text(encoding="utf-8"))
    assert (r["tamano_pellet_mm"], r["empaque_kg"], r["tipo_presentacion"]) == ("3", "5", "Extruido")
    assert r["etapa_reproductores"] and not r["etapa_larva"]
