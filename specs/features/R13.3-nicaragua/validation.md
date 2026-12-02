# R13.3 — Validación (descubrimiento Nicaragua)

## Requisito → evidencia
| REQ | Evidencia | Estado |
|---|---|---|
| REQ-1 | https://w.zeiglerfeed.com/where-to-buy/ (HTML: “Nicaragua: Prilacentro S.A. +505-2341-7152 informacion@prilabsa.com.hn”) | Verificado |
| REQ-2 | DDG “Aquapesca shrimp feed Nicaragua” → https://acuapesca.com/ (Perú, vieiras, RUC 20136740351) + DDG “INPESCA Nicaragua” | Verificado (candidata sin local) |
| REQ-3 | https://servigroups.com/sobre-nosotros/ (“Nicaragua: Servigroup S.A RUC: J0310000354588”) | Verificado (registro) |
| REQ-4 | https://www.megasupply.com/about-us/ · https://www.linkedin.com/company/megasupplyusa (Chinandega, NI) · https://www.facebook.com/MegasupplyNic | Verificado (local) |
| REQ-5 | https://sahlmanseafood.com.ni/productos.php (Camarón Entero de Cultivo 1kg/2kg/4lb, Camarón Cola Shell-on 2kg/4lb/5lb, marca BeeGee); /nuestra-compania.php, /contacto.php (km. 138 Carretera Chinandega El Viejo); https://www.yelu.com.ni/company/8560/SAHLMAN_SEAFOODS_OF_NICARAGUA_SA; https://www.facebook.com/camaronesnica505 | Verificado |
| REQ-6 | DDG: https://inpesca.gob.ni/, https://www.govserv.org/NI/Managua/.../Instituto-Nicaragüense-de-la-Pesca-Y-Acuicultura, https://www.facebook.com/inpescaNic/; https://interfishmarket.com/en/company.aspx?id=108553; https://www.caf.com.ni/venta-local/ | Documentado (bloqueados) |

## Cobertura documentada (investigación — cerrada por cobertura, no por cantidad de filas)
Búsquedas realizadas (DDG html + r.jina.ai + webfetch, 2026-11-20):
- DDG html + r.jina.ai:
  1. “Aquapesca shrimp feed Nicaragua” — INPESCA, Acuapesca, Borgen, GovServ INPESCA, INPESCA Facebook.
  2. “Aquapesca” — Acuapesca (Perú).
  3. “feed para camarón Managua Nicaragua” — Sahlman Seafoods, CAMANICA, CEFAS, etc.
  4. “feed para camarón Nicaragua alimento distribuidor” — varios meros (spurious).
  5. “vendedores de alimentos para camarones Nicaragua” — Camarones Nica FB, Camarones Nica FoodBevg, Sahlman.
  6. “proveedores alimentos para camaron Nicaragua” — resultados varios.
  7. “Servigroup Nicaragua” / “Servigroup.com.ni” / “Servigroup Managua Nicaragua” / “Servigroup S.A. Nicaragua Managua” — nulos relevantes (los resultados encontrados son Servi Group de otras categorías).
  8. “megasupply Managua Chinandega” — Megasupply Nicaragua FB (Chinandega),about-us, cybo megasupply-nicaragua_10.
  9. “megasupply Managua Nicaragua” — resultados nulos en Bing/DDG/Startpage.
  10. “megasupply.net Nicaragua” — Cloudflare (r.jina.ai).
  11. “Cargill alimento para camarón Nicaragua” / “Skretting Nicaragua” — resultados de mercado general (descartados).
  12. “feed programa Dragon”, “megasupply promoción Dragon” — descartados.
- Fetch directo + webfetch/jina:
  - https://w.zeiglerfeed.com/where-to-buy/ (HTML: sección Nicaragua “Prilacentro S.A.”).
  - https://servigroups.com/sobre-nosotros/ (entidad listada bajo Nicaragua).
  - https://acuapesca.com/ (Perú).
  - https://sahlmanseafood.com.ni/productos.php, /nuestra-compania.php, /contacto.php, /inicio.php, /produccion.php.
  - https://www.yelu.com.ni/company/8560/SAHLMAN_SEAFOODS_OF_NICARAGUA_SA.
  - https://www.facebook.com/MegasupplyNic/, https://www.facebook.com/camaronesnica505/ (FB login — no leído).
  - https://www.tecoloco.com.ni/empresas/sahlman-seafoods_1877.aspx (301, Cloudflare).
  - https://www.caf.com.ni/, https://www.caf.com.ni/productos/, https://www.caf.com.ni/venta-local/ (bloqueados).
  - https://r.jina.ai/https://inpesca.gob.ni/ (bloqueado).
  - https://www.megasupply.net/ (Cloudflare — datos en LinkedIn).

## Candidatas sin evidencia local de oferta identificable (no publicadas)
| Candidato | Dato | Nota |
|---|---|---|
| INPESCA — Instituto Nicaragua de la Pesca y Acuicultura | inst. pública “PLANTAS PROCESADORAS PURÍSIMAS” (DDG jina + sovraSite) | Servicio público; registro no prueba oferta comercial |
| CAMANICA — Camarones de Nicaragua S.A. | interfishmarket.com/en/company.aspx?id=108553 | Marketplace; sitio bloqueado en esta sesión |
| CEFAS — caf.com.ni/venta-local | DDG jina “feed para camarón Managua Nicaragua” | Managua; sitio bloqueado en esta sesión |
| Acuapesca | empresa del Perú (acuapesca.com, RUC 20136740351) | “Aquapesca” del roadmap se refiere a él; sin evidencia local en Nicaragua |

## Oferta local de productos identificables confirmada
| Candidato | Evidencia | Datos |
|---|---|---|
| Sahlman Seafoods of Nicaragua S.A. | sahlmanseafood.com.ni/productos.php | Camarón Entero de Cultivo (1kg, 2kg, 4lb); Camarón Cola Shell-on (2kg, 4lb, 5lb); marca BeeGee; teléfono 813 248-5726 / 813 247-5787; dirección km. 138 Carretera Chinandega El Viejo |
| Megasupply | LinkedIn + about-us + FB | Localidad Chinandega; líneas feed, probióticos, equipos |
| Camarones Nica Managua | facebook.com/camaronesnica505 | Managua |

## Conteo
Sin filas publicadas (investigación). CSV/Excel modificados: 0.

## Resultado
`pytest -q`: 390 pasan · commit: 6b0790e (tip — ver `git log -1`).
