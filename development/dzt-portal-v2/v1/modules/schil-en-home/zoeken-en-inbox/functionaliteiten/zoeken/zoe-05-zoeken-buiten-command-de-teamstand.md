# ZOE-05 Zoeken buiten Command: de teamstand

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** buiten Command doorzoekt de route alleen de bronnen die het team daar al ziet. Dat geldt voor iedereen, ook voor de eigenaar. De links wijzen dan naar de schil van Service.
- **Stand in v1:** aan.
- **Wie:** iedereen die mag zoeken.
- **Schermen:** geen eigen scherm in deze module. Het zoekvenster van de schil (`dzt-schil.js:1229`) en het zoekveld van Service (`werk/scherm.js:650`) sturen `team=1` mee; de MCP-tool `dzt_zoeken` ook (`urenmcp/mcp.mjs:470`). Zie [koppelingen](../../koppelingen.md).
- **Routes, functie of taak:** `GET /api/zoek`; de teamstand staat aan als het verzoek op het portaal binnenkomt (`opPortaal`), op Service of Projecten (`opSupport`) of met `team=1` (`zoek/zoek.mjs:222-223`). `opPortaal` en `opSupport` komen uit de host van het verzoek (`server.mjs:1338`, `server.mjs:1345`, `server.mjs:1622`).
- **Regels:**
  - In de teamstand tellen alleen de bronnen met `team: true`: `klanten`, `projecten`, `projecttaken`, `tickets`, `kennis` en `rapporten` (`zoek/zoek.mjs:188`; de vlag staat op `zoek/zoek.mjs:78`, `83`, `92`, `104`, `158`, `161`).
  - `team=1` maakt alleen strenger; buiten Command staat de teamstand altijd aan (`zoek/zoek.mjs:222`).
  - De rechten per bron blijven gelden ([ZOE-03](zoe-03-rechten-per-bron.md)).
  - Links in de teamstand: een project `#project/<id>`; een projecttaak `#project/<project>/<taak>` of `#mijn` voor wie alleen eigen werk ziet; een ticket `#<sleutel>` of `#id/<id>` (`zoek/zoek.mjs:86`, `zoek/zoek.mjs:99`, `zoek/zoek.mjs:110`).
  - Links in Command: een project opent de klant (`#klant/<klant>`); een projecttaak en een ticket krijgen een volledig adres op de host van Projecten of Service (`zoek/zoek.mjs:31-32`, `zoek/zoek.mjs:86`, `zoek/zoek.mjs:99`, `zoek/zoek.mjs:110`).
  - De link van een kennisartikel is in beide standen een volledig adres op het portaal (`zoek/zoek.mjs:159`, `learning/link.mjs:3`).
- **Gegevens:** als [ZOE-01](zoe-01-zoeken-door-alle-modules.md).
- **Toets:** `zoek/toets.mjs` (regels 131-143).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Bepalen van de teamstand | `zoek/zoek.mjs:223` |
| Filter op `team` | `zoek/zoek.mjs:188` |
| `PROJECTEN`, `SERVICE` | `zoek/zoek.mjs:31-32` |
| `opSupport`, `opPortaal` | `server.mjs:1338`, `server.mjs:1345` |
