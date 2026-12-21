# NOT-08 Tekst onderaan aanvullen

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** tekst onderaan een bestaande notitie zetten zonder versie mee te sturen, dus zonder conflict. Bedoeld voor Claude en snelle aanvullingen.
- **Stand in v1:** aan (`notities.mjs:304-311`).
- **Wie:** `notitie.schrijven` en de notitie moet zichtbaar zijn (`notities.mjs:305`, `notities.mjs:307`).
- **Schermen:** geen scherm in `app.js` of `portaal/portaal.js` gevonden; de MCP-tools `notitie_schrijven` met id (`mcp.mjs:258-268`) en `notitie_aanvullen` (`urenmcp/mcp.mjs:1441-1444`, die de route intern aanroept in `urenmcp/mcp.mjs:498-502`) gebruiken de route (zie [koppelingen](../koppelingen.md)).
- **Routes, functie of taak:** `POST /api/notities/:id/aanvullen` (`notities.mjs:304-311`).
- **Regels:** tekst niet leeg en hooguit 20.000 tekens (`notities.mjs:306`). De nieuwe tekst komt na een witregel onder de bestaande tekst, zonder witruimte aan het eind (`notities.mjs:308`). De vorige stand wordt een versie (`bewaar`, `notities.mjs:81-86`). Audit `notitie.aangevuld` (`notities.mjs:309`).
- **Gegevens:** schrijft `notitie`, `notitie_versie`; `audit_event`.
- **Toets:** geen eigen blok gevonden in de gelezen kopregels `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/notities/:id/aanvullen'` | `notities.mjs:304` |
