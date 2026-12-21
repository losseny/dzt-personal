# ASS-36 Een webofferte-bundel publiceren

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude zet een zip met de webpagina van een offerte bij het concept van die offerte. De status blijft concept; de klant ziet het pas als de offerte op verstuurd gaat.
- **Stand in v1:** aan, lokaal (ASS-15) en op afstand (ASS-16) (`server.mjs:388`). `[gecontroleerd]`.
- **Wie:** de eigenaar; op afstand het agent-account.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** tool `offerte_webversie` (`mcp-tools.mjs:394-404`; `POST /api/offertes/:id/web`).
- **Regels:** de zip als base64 van 20 tot 14 000 000 tekens, volgens de beschrijving hooguit 10 MB (`mcp-tools.mjs:400`); het antwoord zegt dat het een concept is (`mcp-tools.mjs:403`). Wat de route keurt (alleen bij een concept, de `ref` gelijk aan het offertenummer) staat in de beschrijving (`mcp-tools.mjs:395-398`) en hoort bij de module Klantportaal.
- **Gegevens:** via de route van de webofferte.
- **Toets:** geen toets gevonden die deze tool aanroept.
- **Zekerheid:** `[gecontroleerd]` voor de tool; de keuring van de route is `[alleen documentatie]` in deze module.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offerte_webversie` | `mcp-tools.mjs:394` |
