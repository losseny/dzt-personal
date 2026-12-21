# ASS-31 Een klantprofiel of contactpersoon bijwerken

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude werkt het profiel van een klant bij (domeinen, website, telefoon, type, sector en meer) of voegt een contactpersoon toe, werkt er een bij of haalt er een weg, op wat de eigenaar in het gesprek zegt.
- **Stand in v1:** geregistreerd lokaal en op afstand (`mcp-tools.mjs:58-60`); de routes staan niet in `AGENT_ROUTES` (`server.mjs:380-388`), op afstand dus 404. Volgens het commentaar mag alleen een admin schrijven (`mcp-tools.mjs:218-219`). `[gecontroleerd]`.
- **Wie:** de eigenaar lokaal; de route keurt het recht.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** tools `klant_bijwerken` (`mcp-tools.mjs:257-266`; `POST /api/klanten/:id/profiel`) en `contact_opslaan` (`mcp-tools.mjs:268-274`; `POST /api/klanten/:id/contact`).
- **Regels:** de velden van het profiel staan vast (`strict`), een leeg veld wist het (`mcp-tools.mjs:258`, `mcp-tools.mjs:261-265`); een contact-id is 32 tot 36 tekens; `weg: true` haalt de contactpersoon weg (`mcp-tools.mjs:269`, `mcp-tools.mjs:271`).
- **Gegevens:** via de routes van Klanten.
- **Toets:** geen toets gevonden die deze tools aanroept.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klant_bijwerken`, `contact_opslaan` | `mcp-tools.mjs:257`, `mcp-tools.mjs:268` |
