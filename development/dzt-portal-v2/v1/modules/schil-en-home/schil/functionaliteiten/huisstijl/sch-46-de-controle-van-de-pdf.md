# SCH-46 De controle van de gemaakte PDF

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na het maken kijkt een Python-script de PDF na op lege pagina's, een kop die los onderaan een pagina staat en iets dat buiten de marge loopt. De uitkomst is groen of een lijst punten in gewone taal.
- **Stand in v1:** aan als deel van SCH-43; geen eigen flag (`huisstijl/routes.mjs:130-131`). `[gecontroleerd]`.
- **Wie:** geen eigen recht.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen eigen route. `pythonControle(pdf)` (`huisstijl/routes.mjs:45-56`) start `huisstijl/controle.py`; `oordeel(c)` (`huisstijl/routes.mjs:59-66`).
- **Regels:** het script krijgt de PDF op stdin en draait met de optie `-I` (`huisstijl/routes.mjs:48`, `huisstijl/routes.mjs:54`); na 30000 ms wordt het gestopt (`huisstijl/routes.mjs:49`). Een fout, een andere exitcode dan 0 of onleesbare uitvoer geeft `gedaan: false` (`huisstijl/routes.mjs:51-52`); het document is dan niet groen en krijgt het punt dat de PDF zelf nagekeken moet worden (`huisstijl/routes.mjs:60`). Het script meldt per pagina: leeg als er geen tekst en geen plaatje is (`huisstijl/controle.py:50-52`); buiten de marge als tekst of een tekening die smaller is dan 98 procent van de pagina binnen 6 mm van de rand komt (`huisstijl/controle.py:21`, `huisstijl/controle.py:53-59`); kop onderaan als de laatste regel van een pagina die niet de laatste is helemaal vet is met een grootte van minstens 11,5 pt (`huisstijl/controle.py:22`, `huisstijl/controle.py:60-63`). De uitvoer is één JSON-regel met alleen paginanummers (`huisstijl/controle.py:64`). Het script zoekt PyMuPDF in `offertekit/pylib` (`huisstijl/controle.py:18`).
- **Gegevens:** de uitkomst staat in `stijl_document.controle`, `paginas` en `groen` (`huisstijl/routes.mjs:132-137`).
- **Toets:** `huisstijl/toets.mjs:99`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `pythonControle`, `oordeel` | `huisstijl/routes.mjs:45`, `huisstijl/routes.mjs:59` |
| `main` in `controle.py` | `huisstijl/controle.py:30` |
