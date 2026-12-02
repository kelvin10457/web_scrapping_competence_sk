"""Reconstruye el cierre ecuatoriano desde fuentes comerciales sin leer ningún master."""
from __future__ import annotations

import argparse
import csv
import re
import tempfile
import unicodedata
from collections import defaultdict
from pathlib import Path

import pandas as pd
from openpyxl import load_workbook

import powerbi
import schema
from paises.ecuador import FUENTES

ROOT = Path(__file__).resolve().parents[1]
PASANTE = ROOT / "contexto_para_verificar/pasante/BI202data_comparativa_por_SKU_y_competidores.xlsx"
CIERRE = ROOT / "data/cierres/ecuador"
AUDITORIA = ROOT / "data/cierres/evidencia_ecuador"
MARCAS = {"BIOMAR": "BioMar", "HAID": "HAID", "AGRIPAC": "Agripac", "NICOVITA": "Nicovita",
          "CARGILL": "Cargill", "NALTECH /AQUATECH": "Naltech Aquatech", "PRILABSA": "Prilabsa"}
PROCESOS = {"micro extruido": "Microextruido", "extrusado": "Extruido",
            "crumble": "Granulado", "quebrantado": "Granulado"}
# Quistes, biomasa natural y materia prima, no las dietas formuladas EZ Artemia,
# Shrimp Meal (Starter 55-15) ni Pre-Mix PL (mini-pellet de raceway).
NO_DIETA = re.compile(r"artemia cysts|cistos de artemia|biomasa de artemia congelada|"
                      r"artemia adulta congelada|^espirulina\b", re.I)


def tamano_pasante(particula, nombre):
    texto = str(particula or "").strip().lower().replace(",", ".")
    m = re.fullmatch(r"(<)?\s*(\d+(?:\.\d+)?)\s*(?:(?:-|a)\s*(\d+(?:\.\d+)?))?\s*(micras|mm)?", texto)
    if not m:
        return None
    escala = 1000 if m[4] == "micras" or (not m[4] and "micras" in nombre.lower()) else 1
    limites = [f"{float(n) / escala:g}" for n in (m[2], m[3]) if n]
    return ("<" if m[1] else "") + "-".join(limites)


def leer_pasante(path):
    wb = load_workbook(path, read_only=True, data_only=True)
    try:
        filas = iter(wb["reporte_viejo"])
        encabezado = [str(c.value).strip() for c in next(filas)]
        for n, fila in enumerate(filas, 2):
            c = dict(zip(encabezado, fila))
            nombre = str(c["SKU"].value or "").strip()
            marca = str(c["COMPETIDOR"].value or "").strip().upper()
            if not nombre or NO_DIETA.search(nombre):
                continue
            proceso = str(c["Proceso"].value or "").strip().lower()
            if re.search(r"premezcla|aditivo|suplemento|harina|extracto", proceso):
                continue
            empresa = MARCAS.get(marca, marca)
            if empresa == "Prilabsa":
                # En el catálogo la línea Advance Feed es de Mackay y ya tiene
                # sus cuatro tallas. «Flake Negro (Zeiler)» contradice la marca
                # del catálogo: no atribuir una nueva dieta a otro fabricante.
                continue
            if not empresa:
                continue
            talla = tamano_pasante(c["Partícula"].value, nombre)
            prot = c["Proteína"].value
            if isinstance(prot, (float, int)) and "%" in c["Proteína"].number_format:
                prot = round(100 * prot, 6)
            candidato = re.search(r"(\d+(?:[.,]\d+)?)\s*%", nombre)
            candidatos = [(schema.normalize_proteina(prot), "columna"),
                          (schema.normalize_proteina(candidato[1]) if candidato else None, "nombre")]
            grado, regla = schema.resolver_campo(candidatos, [schema.regla_preferir("nombre")])
            etapa = str(c["Etapa de crecimiento"].value or "").strip()
            texto_etapas = re.sub(r"pre\s+engorde", "preengorda", etapa + " " + nombre, flags=re.I)
            etapas = schema.detectar_etapas(re.sub(r"pre\s+cr[ií]a", "precría", texto_etapas, flags=re.I))
            tipo = schema.normalize_presentacion(PROCESOS.get(proceso, proceso.capitalize()))
            row = dict(pais="ecuador", empresa=empresa, nombre_producto=nombre,
                       es_producto_de_salud=True if etapa.lower() == "salud" else
                       (True if schema.detect_es_producto_de_salud(nombre) else None),
                       tipo_presentacion=tipo, proteina_pct=grado, tamano_pellet_mm=talla,
                       etapa_skt=schema.etapa_skt_from_row(etapas, talla), **schema.columnas_etapa(etapas),
                       _fuentes=[f"pasante:reporte_viejo!{n}"])
            row["particula_min_mm"], row["particula_max_mm"] = schema.parse_particula_range(talla)
            if regla == "nombre":
                schema.registrar_conflicto(row, "proteina_pct", grado, regla, candidatos)
            yield row
    finally:
        wb.close()


def leer_web(carpeta):
    for fuente in FUENTES:
        with (carpeta / f"{fuente}.csv").open(encoding="utf-8-sig", newline="") as f:
            for n, row in enumerate(csv.DictReader(f), 2):
                if row["pais"] != "ecuador" or not schema.enlace_web(row["fuente_url"]):
                    raise ValueError(f"Fila sin país/URL comercial: {fuente}:{n}")
                if NO_DIETA.search(row["nombre_producto"]):
                    continue
                row = {k: v or None for k, v in row.items()}
                for campo in powerbi.DECIMAL_COLUMNS:
                    row[campo] = float(row[campo]) if row[campo] is not None else None
                for campo in powerbi.BOOLEAN_COLUMNS:
                    if row[campo] is not None:
                        row[campo] = {"True": True, "False": False}[row[campo]]
                row["_fuentes"] = [f"web:{fuente}.csv:{n} {row['fuente_url']}"]
                yield row


def clave_nombre(row):
    nombre = row["nombre_producto"].replace("–", "-").replace("—", "-")
    s = unicodedata.normalize("NFKD", nombre).encode("ascii", "ignore").decode().lower()
    marca = row["empresa"]
    if marca == "HAID":
        s = re.sub(r"^haid\s+", "", s)
        s = re.sub(r"\s+\d[\d\s.%-]*$", "", s)
    if marca == "Nicovita":
        s = s.removeprefix("nicovita ")
    if marca == "Cargill":
        s = s.replace("aquaexcel", "aquaxcel").replace("osmo", "osm").replace("%", "")
    return re.sub(r"\s+", "", s.replace(",", "."))


def conciliar(filas):
    """Clave comercial estricta; completar vacíos sólo si hay una variante inequívoca."""
    grupos = defaultdict(list)
    for row in filas:
        grupos[row["empresa"], clave_nombre(row)].append(row)
    salida = []
    atributos = ("particula_min_mm", "particula_max_mm", "proteina_pct", "tipo_presentacion")
    def cubre(parcial, completa):
        # «<0.15» es un calibre publicado, no un mínimo faltante que se
        # pueda completar como 0.15 o como el inicio de un intervalo.
        return ((parcial[:2] == (None, None) or parcial[:2] == completa[:2]) and
                all(a is None or a == b for a, b in zip(parcial[2:], completa[2:])))

    for grupo in grupos.values():
        def firma(row):
            return tuple(row[c] for c in atributos)
        firmas = {firma(r) for r in grupo}
        por_sku = {}
        for r in grupo:  # web primero, pasante después
            f = firma(r)
            compatibles = [g for g in firmas if cubre(f, g)]
            maximas = [g for g in compatibles if not any(
                h != g and cubre(g, h) for h in compatibles)]
            clave = maximas[0] if len(maximas) == 1 else f
            if clave not in por_sku:
                por_sku[clave] = {**r, "_fuentes": list(r["_fuentes"])}
                continue
            base = por_sku[clave]
            base["_fuentes"].extend(r["_fuentes"])
            for col in powerbi.POWERBI_COLUMNS:
                if base.get(col) is None:
                    base[col] = r.get(col)
                elif col in powerbi.BOOLEAN_COLUMNS + ["etapa_skt"] and r.get(col) is not None:
                    candidatos = [(base[col], base["_fuentes"][0]), (r[col], r["_fuentes"][0])]
                    valor, regla = schema.resolver_campo(candidatos, [schema.regla_preferir(candidatos[0][1])])
                    if regla != "unico":
                        schema.registrar_conflicto(base, col, valor, regla, candidatos)
            base.setdefault("_conflictos", []).extend(r.get("_conflictos", []))
        salida.extend(por_sku.values())
    return salida


def publicar(pasante=PASANTE):
    filas = conciliar([*leer_web(ROOT / "data/processed/ecuador"), *leer_pasante(pasante)])
    df = pd.DataFrame(filas)
    with tempfile.TemporaryDirectory(dir=CIERRE.parent) as tmp:
        libros = powerbi.escribir_todo(df, Path(tmp), human_path=None)
        if not libros or powerbi.AVISOS:
            raise ValueError(f"Cierre inválido: {powerbi.AVISOS}")
        nuevos = {p.name for p in libros}
        for p in libros:
            p.replace(CIERRE / p.name)
        for p in CIERRE.glob("*.xlsx"):
            if p.name not in nuevos:
                p.unlink()
    AUDITORIA.mkdir(exist_ok=True)
    with (AUDITORIA / "origenes.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["libro", "fila_excel", "nombre_producto", "origen"])
        for marca, g in df.groupby("empresa"):
            for n, (_, r) in enumerate(g.iterrows(), 2):
                for origen in r["_fuentes"]:
                    w.writerow([f"{marca}.xlsx", n, r.nombre_producto, origen])
    pd.DataFrame(schema.conflictos_de(filas), columns=schema.CONFLICTO_COLUMNS).to_csv(
        AUDITORIA / "_conflictos.csv", index=False)
    print(df.groupby("empresa").size().to_string(), f"\nTotal: {len(df)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pasante", type=Path, default=PASANTE)
    publicar(parser.parse_args().pasante)
