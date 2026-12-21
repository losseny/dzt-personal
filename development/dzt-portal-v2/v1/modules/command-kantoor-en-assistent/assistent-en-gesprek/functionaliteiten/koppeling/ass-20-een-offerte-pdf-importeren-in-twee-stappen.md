# ASS-20 Een offerte-PDF importeren in twee stappen

**Module:** [Assistent en gesprek](../../assistent-en-gesprek.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Claude leest een offerte-PDF van de lokale schijf en vraagt eerst alleen een voorstel (gelezen velden, klant, bedragen). Pas na het ja van de eigenaar in het gesprek volgt een tweede aanroep die de offerte importeert, met dezelfde sha256.
- **Stand in v1:** aan in de lokale koppeling; niet op afstand. `[gecontroleerd]`.
- **Wie:** de eigenaar (lokaal).
- **Schermen:** geen scherm; het antwoord geeft een link naar `#offerte/<id>` (`mcp.mjs:212`).
- **Routes, functie of taak:** tool `offerte_importeren` (`mcp.mjs:171-213`; `POST /api/offertevoorbeeld` zonder ja, `POST /api/offerteimport` met ja); het lezen in `leesOffertePdf` (`mcp.mjs:159-170`).
- **Regels:**
  - Alleen een absoluut pad op een lokale schijf naar een `.pdf`, gekeurd op de tekst vóór het openen; geen netwerkpad (`mcp.mjs:160-163`).
  - Hooguit 6 MB; het bestand moet met `%PDF-` beginnen (`mcp.mjs:159`, `mcp.mjs:166-168`).
  - Zonder `ja`: alleen het voorstel en de melding dat er niets is geïmporteerd (`mcp.mjs:157-158`, `mcp.mjs:207`).
  - Met `ja`: de sha256 is verplicht en moet gelijk zijn aan die van het bestand nu; met `klant_id` ook `status` (`mcp.mjs:208-209`). Zonder `klant_id` kiest de server de klant alleen als die zeker is (`automatisch: true`) (`mcp.mjs:210-211`).
  - Optioneel een Harvest-estimate als bron van de velden (`mcp.mjs:184-191`).
- **Gegevens:** via de offerteroutes.
- **Toets:** geen toets gevonden die deze tool aanroept.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `offerte_importeren`, `leesOffertePdf`, `NOG_NIETS` | `mcp.mjs:171`, `mcp.mjs:159`, `mcp.mjs:157` |
