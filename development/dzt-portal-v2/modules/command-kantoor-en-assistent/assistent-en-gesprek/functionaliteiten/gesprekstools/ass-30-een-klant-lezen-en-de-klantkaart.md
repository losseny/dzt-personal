# ASS-30 Een klant lezen en de klantkaart

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zoekt een klant op naam of id en leest het profiel met domeinen en contactpersonen (`klant_lezen`), of de feiten als korte kaart, één regel per feit, met de datum van de laatste zakelijke mail (`klant_feiten`).
- **Stand in v1:** geregistreerd lokaal en op afstand (`mcp-tools.mjs:58-60`). De routes `/api/klanten` en `/api/werkklant/:id/feiten` staan niet in `AGENT_ROUTES` (`server.mjs:380-388`), dus op afstand geeft de server 404 (`server.mjs:1542`). `[gecontroleerd]`.
- **Wie:** de eigenaar lokaal.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** tools `klant_lezen` (`mcp-tools.mjs:220-235`; `GET /api/klanten`, `GET /api/klanten/:id`) en `klant_feiten` (`mcp-tools.mjs:237-255`; `GET /api/klanten`, `GET /api/werkklant/:id/feiten`, `GET /api/v1/koppeling/zoek?klant=`).
- **Regels:**
  - Past meer dan één naam, dan een lijst van hooguit 15 om uit te kiezen (`mcp-tools.mjs:230`, `mcp-tools.mjs:248`); `klant_feiten` slaat inactieve klanten over (`mcp-tools.mjs:247`).
  - `klant_feiten` antwoordt kort: tekst of JSON zonder lege velden (`doeKort`, `mcp-tools.mjs:44`); de tekst komt uit `feitenTekst` (`mcp-tools.mjs:19`, `mcp-tools.mjs:254`).
  - Faalt het lezen van de mail, dan alleen de ticketdatum (`mcp-tools.mjs:252-253`).
- **Gegevens:** via de routes van Klanten en DZT Mail.
- **Toets:** geen toets gevonden die deze tools aanroept.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `klant_lezen`, `klant_feiten`, `doeKort` | `mcp-tools.mjs:220`, `mcp-tools.mjs:237`, `mcp-tools.mjs:44` |
