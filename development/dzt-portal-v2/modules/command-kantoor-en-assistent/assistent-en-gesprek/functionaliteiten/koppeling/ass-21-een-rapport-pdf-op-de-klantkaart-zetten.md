# ASS-21 Een rapport-PDF op de klantkaart zetten

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet een rapport-PDF (bijvoorbeeld een Health Check) bij een klant in Command, in twee stappen: eerst een voorstel met klant, soort, titel, datum en sha256, pas na het ja van de eigenaar het opslaan.
- **Stand in v1:** aan in de lokale koppeling; niet op afstand. `[gecontroleerd]`.
- **Wie:** de eigenaar (lokaal).
- **Schermen:** geen scherm; het antwoord geeft een link naar `#klant/<id>` (`mcp.mjs:244`).
- **Routes, functie of taak:** tool `rapport_opslaan` (`mcp.mjs:216-245`; `GET /api/klanten/:id`, `POST /api/documenten`); de velden uit de bestandsnaam met `voorstelUit` (`mcp.mjs:20`, `mcp.mjs:236`).
- **Regels:**
  - Dezelfde padkeuring als ASS-20, hooguit 10 MB (`mcp.mjs:235`).
  - Soort `health-check`, `rapport` of `overig`; zicht `openbaar`, `intern` (standaard) of `vertrouwelijk` (`mcp.mjs:227`, `mcp.mjs:231`, `mcp.mjs:237`).
  - Zonder `ja` alleen het voorstel; met `ja` moet de sha256 gelijk zijn aan die van het bestand nu (`mcp.mjs:239-242`).
  - Het document krijgt `bron: 'mcp'` (`mcp.mjs:243`).
- **Gegevens:** via de documentroutes van Klanten.
- **Toets:** geen toets gevonden die deze tool aanroept.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `rapport_opslaan` | `mcp.mjs:216` |
