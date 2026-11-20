# R13.3 — Plan

## Archivos que se tocan
- `specs/features/R13.3-nicaragua/requirements.md`, `plan.md`, `validation.md` — spec SDD.
- `src/paises/nicaragua/README.md` — registro de investigación (sección R13.3).

## Pasos
1. Validar fuentes (DDG html + r.jina.ai + webfetch/Bing/Startpage): Prilacentro (w.zeiglerfeed.com/where-to-buy/), Acuapesca (acuapesca.com), Servigroup (servigroups.com/sobre-nosotros), Megasupply (megasupply.com/about-us, linkedin.com/company/megasupplyusa), Sahlman (sahlmanseafood.com.ni), Camarones Nica (facebook.com/camaronesnica505).
2. Validar oferta local de productos identificables: Sahlman (productos.php, nuestra-compania.php, contacto.php).
3. Validar candidatas sin evidencia local: INPESCA, CAMANICA, CEFAS (sitios bloqueados en sesión).
4. Completar `validation.md` (cobertura documentada).
5. `pytest -q` completo verde.
6. Marcar `[x]` en el roadmap → commit `R13.3: ...`.

## ¿Cambia la constitución?
No. No hay cambio de esquema, parsers ni datos nuevos.
