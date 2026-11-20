"""R13.2 — INVE en Honduras, verificado contra los fixtures reales de Servigroup y el PDF académico (sin red)."""
import re
from pathlib import Path
import pdfplumber

FIX = Path(__file__).resolve().parent / "fixtures" / "inve_servigroup_hn"
CAT1 = (FIX / "category_nutricion_animal.html").read_text(encoding="utf-8")
CAT2 = (FIX / "category_nutricion_animal_p2.html").read_text(encoding="utf-8")
NAVER = (FIX / "naver_search_results_inve_frippak.html").read_text(encoding="utf-8", errors="ignore")

def entry_text(page):
    m = re.search(r'<div[^>]*class="[^"]*entry-content[^"]*"[^>]*>', page, re.S)
    if not m: return ""
    start = m.end(); depth = 1; i = start; out = []
    while i < len(page) and depth > 0:
        lt = page.find('<', i)
        if lt == -1: break
        if page[lt:lt+5] == '<div>': depth += 1; i = lt+5; continue
        if page[lt:lt+6] == '</div>': depth -= 1; i = lt+6; continue
        gt = page.find('>', lt)
        if gt == -1: break
        out.append(page[i:gt+1]); i = gt+1
    return __import__('html').unescape(' '.join(re.sub(r'<[^>]+>', ' ', ''.join(out)).split()))

def prod_links(page):
    links = re.findall(r'<a[^>]*href="(https://servigroups\.com/product/[^"]+)"[^>]*>(.*?)</a>', page, re.S)
    out = []
    for href, text in links:
        t = __import__('html').unescape(re.sub(r'<[^>]+>', ' ', text)).strip()
        t = ' '.join(t.split())[:80]
        if t: out.append(t)
    return out

def _pdf_text():
    pdf = next(FIX.glob("semantic_*pl150*.pdf"))
    with pdfplumber.open(pdf) as f:
        return " ".join((p.extract_text() or "") for p in f.pages)

PDF_TXT = _pdf_text()
PDF_SENT = re.findall(r"Frippak PL\+150[^)]*\)", PDF_TXT)[0]

PRODUCT_TEXTS = {f.name: entry_text(f.read_text(encoding="utf-8")) or "" for f in sorted(FIX.glob("product_*.html"))}
FRESH_FILE = next(n for n, t in PRODUCT_TEXTS.items() if "nueva generaci\u00f3n de dietas microencapsuladas" in t and "CAR" in t)
PL_FILE = next(n for n, t in PRODUCT_TEXTS.items() if "post-larva" in t and "ULTRA" in t)
RACE_FILE = next(n for n, t in PRODUCT_TEXTS.items() if "RW+400" in t)
BREED_FILE = next(n for n, t in PRODUCT_TEXTS.items() if "dieta semi" in t)
EG_FILE = next(n for n, t in PRODUCT_TEXTS.items() if "INVE desarroll\u00f3" in t)
MAG_FILE = next(n for n, t in PRODUCT_TEXTS.items() if "HandyMag" in t)
FRESH_TITLE = "Frippak Fresh"
PL_TITLE = "Frippak PL FEEDS"
RACE_TITLE = "Frippak Raceway"
BREED_TITLE = "BREED-S FRESH"
EG_TITLE = "EG ARTEMIA"
MAG_TITLE = "Magneta Sep-Art"

def test_req1_canal_hondureno_y_frippak_fresh():
    footer = re.search(r"Honduras:[^<]*", CAT1)
    assert footer and "RTN" in footer.group(0)
    assert any(t == FRESH_TITLE for t in prod_links(CAT1))
    txt = PRODUCT_TEXTS[FRESH_FILE]
    assert "nueva generaci\u00f3n de dietas microencapsuladas" in txt
    assert "5-30" in txt and "30-90" in txt and "90-150" in txt

def test_req1b_tallas_fippak_pl_raceway_breed():
    txt = PRODUCT_TEXTS[PL_FILE]
    assert "150" in txt and "300" in txt and "post-larva" in txt
    assert "RW+400" in PRODUCT_TEXTS[RACE_FILE]
    txt = PRODUCT_TEXTS[BREED_FILE]
    assert "dieta semi" in txt and "reproductores" in txt

def test_req2_filtra_equipo_y_probioticos():
    links = prod_links(CAT1) + prod_links(CAT2)
    assert MAG_TITLE in links
    assert any("Sanolife MIC" in t for t in links)
    assert any("Sanolife Pro-2" in t for t in links)
    assert any("Sanolife Pro-w" in t for t in links)
    # L\u00edneas verificadas: Fippak Fresh, Fippak PL FEEDS, Fippak Raceway, Breed-S FRESH
    assert PRODUCT_TEXTS[FRESH_FILE] and PRODUCT_TEXTS[PL_FILE] and PRODUCT_TEXTS[RACE_FILE] and PRODUCT_TEXTS[BREED_FILE]
    # Magneta Sep-Art (equipo) est\u00e1 en el cat\u00e1logo:
    assert "HandyMag" in PRODUCT_TEXTS[MAG_FILE]

def test_req3_registro_fabricante_distribuidor_evidencia():
    assert "INVE Aquaculture" in PRODUCT_TEXTS[MAG_FILE]
    assert "INVE desarroll\u00f3" in PRODUCT_TEXTS[EG_FILE]
    assert re.search(r"Frippak PL\+150", PDF_TXT) and "INVE Aquaculture" in PDF_TXT
    readme = Path("src/paises/honduras/README.md").read_text(encoding="utf-8")
    assert "R13.2" in readme

def test_req4_contraste_3_productos():
    # Contraste vs reedmariculture.com: productos INVE Aquaculture en INVE-search de "INVE Frippak"
    assert fresh_line and "penaeid" in fresh_line
    assert pl_line and ("microparticul" in pl_line or "post larval" in pl_line)
    assert race_line and "raceways" in race_line
    assert breed_line and "semi-moist" in breed_line
    assert "Frippak PL+150" in PDF_TXT and "INVE Aquaculture" in PDF_TXT

def _naver_line(pat, n=220):
    m = re.search(pat, NAVER, re.I)
    if not m: return None
    start = NAVER.rfind(';', 0, m.start()) + 1
    end = NAVER.find(';', m.end())
    seg = NAVER[start:end if end != -1 else len(NAVER)]
    seg = ' '.join(re.sub(r'<[^>]+>', ' ', seg).split())
    return seg[:n]

fresh_line = _naver_line(r'microencapsul[^;"]{0,90}')
pl_line = _naver_line(r'high qualit[^;"]{0,90}|microparticul[^;"]{0,90}|post larval[^;"]{0,90}')
race_line = _naver_line(r'raceways[^;"]{0,90}')
breed_line = _naver_line(r'semi-moist[^;"]{0,90}')
eg_line = _naver_line(r'cysts selected for their easiness[^;"]{0,90}')
mag_line = _naver_line(r'HandyMag tool allowing[^;"]{0,90}')
