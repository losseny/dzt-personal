# BEV-07 De lijst Beveiliging in Service

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker ziet per klant de meldingen die zijn systemen raken, elk als een kaart met de ernst, het contract, de zekerheid, de samenvatting, de vervolgstap, de link naar de openbare melding en de knoppen die bij de rij horen.
- **Stand in v1:** aan voor de eigenaar in elke stand van de bot; voor het team alleen in de stand `aan` (`beveiliging/bot.mjs:257-258`). Met de beginwaarden (`schaduw`) ziet alleen de eigenaar de lijst.
- **Wie:** de eigenaar ziet alles; het team (`werk.gebruiken`, geen agent) ziet alleen de rijen met contract (`beveiliging/bot.mjs:246-247`, `beveiliging/bot.mjs:260`).
- **Schermen:** Service, pagina `#beveiliging` (`werk/scherm.js:1400-1438`); bereikbaar via de link Beveiliging in het blok Support deze week (`werk/scherm.js:1485`) en via de regel op Home (BEV-17). De pagina hoort in het menu bij Wie doet wat en heeft de titel Beveiliging (`werk/scherm.js:4996`, `werk/scherm.js:4998`). Voor een partner bestaat de pagina in het scherm niet (`werk/scherm.js:4995`).
- **Routes, functie of taak:** `GET /api/beveiliging` (`beveiliging/bot.mjs:256-270`); het pad staat in `WERK_PAD`, zodat het ook op de hosts van Werk bereikbaar is (`server.mjs:250`, `server.mjs:1339`).
- **Regels:**
  - Geen toegang geeft 404 (`beveiliging/bot.mjs:258`). Het scherm toont bij elke fout van de route dezelfde tekst: dat de bot nog in de schaduw staat (`werk/scherm.js:1402`).
  - De lijst bevat treffers die niet de stand `nee` hebben en in de laatste 90 dagen zijn gewijzigd, hooguit 400, nieuwste eerst opgehaald (`beveiliging/bot.mjs:260-261`).
  - Volgorde in het antwoord: misbruikt eerst, dan de ernst (kritiek, hoog, middel, laag, zonder), dan de vroegste uiterste datum (`beveiliging/bot.mjs:243`, `beveiliging/bot.mjs:267`).
  - Per rij komt de vervolgstap mee (BEV-05) met de apparaten: id, soort, naam en IP-adres (`beveiliging/bot.mjs:141`, `beveiliging/bot.mjs:146`, `beveiliging/bot.mjs:264-265`). Het veld `producten` gaat niet mee (`beveiliging/bot.mjs:265`).
  - Het antwoord bevat ook de stand van de bot, of de lezer de eigenaar is en per bron het tijdstip van de laatste keer ophalen (`beveiliging/bot.mjs:268-269`).
  - Het scherm verdeelt de rijen in Met contract en Zonder contract; het tweede deel alleen voor de eigenaar (`werk/scherm.js:1431`, `werk/scherm.js:1436-1437`).
  - Elk apparaat onder Waar is een link naar de documentatie van dat apparaat (`werk/scherm.js:1424`).
  - De samenvatting krijgt de aanduiding "(AI)" (`werk/scherm.js:1421`).
  - Bovenaan staat een link naar een artikel in de kennisbank met een vast adres (`werk/scherm.js:1435`).
- **Gegevens:** leest `advisory_treffer`, `advisory`, `klant`, `project`, `werkitem`, `offerte`, `projectdoc`, `care_contract`, `gebruiker`, `beveiliging_cursor`, `feature_flag`.
- **Toets:** `beveiliging/toets.mjs:153-161` (schaduw: het team 404, de eigenaar de lijst), `beveiliging/toets.mjs:338-345` (aan: het team alleen met contract; een agent niet).
- **Zekerheid:** `[gecontroleerd]`; het scherm is gelezen, niet in een browser bekeken.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `GET /api/beveiliging`, `LIJST`, `ERNST_ORDE`, `isEigenaar`, `team` | `beveiliging/bot.mjs:256`, `beveiliging/bot.mjs:238`, `beveiliging/bot.mjs:243`, `beveiliging/bot.mjs:246`, `beveiliging/bot.mjs:247` |
| `beveiligingPagina`, `ERNST_TAG` | `werk/scherm.js:1400`, `werk/scherm.js:1399` |
| De route `#beveiliging` in het scherm | `werk/scherm.js:4995`, `werk/scherm.js:5006` |
| `maakBeveiligingRoutes` ingehangen | `server.mjs:1065` |
