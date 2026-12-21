# HRO-19 Een taak afvinken of weer openzetten in Notion

**Module:** [HR en offboarding](../hr-en-offboarding.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar tikt op het rondje voor een taak; de server zet het vinkje van die taak in Notion aan of uit. Na afvinken kan hij met Ongedaan terug.
- **Stand in v1:** aan. Het is het enige dat deze module in Notion schrijft (`offboarding/routes.mjs:6`, `offboarding/scherm.js:3`).
- **Wie:** alleen de eigenaar.
- **Schermen:** Command `#offboarding`: het rondje bij een taak in Vandaag en Blokkades (`offboarding/scherm.js:75-81`, `offboarding/scherm.js:118`, `offboarding/scherm.js:136`); daarna een melding met Ongedaan (`offboarding/scherm.js:64-66`).
- **Routes, functie of taak:** `POST /api/offboarding` met `{ blok, af }` (`offboarding/routes.mjs:93-117`); scherm `zet` (`offboarding/scherm.js:53-74`).
- **Regels:**
  - Zonder Notion 409 (`offboarding/routes.mjs:95`); `blok` moet een Notion-id zijn en `af` ja of nee, anders 400 (`offboarding/routes.mjs:97`).
  - De bewaarde lezing wordt vastgezet, zodat een tweede vinkje wacht (`offboarding/routes.mjs:98`).
  - Alleen een taak uit de laatste lezing, anders 404 (`offboarding/routes.mjs:99-100`).
  - Vlak voor het schrijven vers gelezen: een `to_do` onder dezelfde ouder, niet in de prullenbak of gearchiveerd, anders 404; een leesfout 502 (`offboarding/routes.mjs:101-104`). Is de tekst veranderd: 409 "ververs eerst" (`offboarding/routes.mjs:105`).
  - Staat het vinkje al zo: niets schrijven en geen audit (`offboarding/routes.mjs:107`).
  - Alleen `to_do.checked` wordt geschreven en daarna teruggelezen (`offboarding/routes.mjs:109-110`).
  - Niet geschreven en de oude stand: 502 zonder audit (`offboarding/routes.mjs:112`).
  - Audit `notion.vink` op `notion_blok` met alleen het blok-id, van, naar, of het schrijven lukte en of het teruglezen klopte (`offboarding/routes.mjs:113`).
  - Kan de stand niet worden bevestigd: `onbekend: true`; de bewaarde stand blijft (`offboarding/routes.mjs:114`); het scherm zegt "kijk in Notion" en ververst (`offboarding/scherm.js:60`).
  - Gelukt: de bewaarde lezing wordt meteen bijgewerkt (`offboarding/routes.mjs:115-116`).
  - Het scherm laat één vinkje tegelijk toe en zet de knoppen zolang uit (`offboarding/scherm.js:52-57`); bij 404 of 409 ververst het (`offboarding/scherm.js:69`).
  - De route staat niet in de lijst zonder bon; een `POST` zonder `Idempotency-Key` geeft 428 (`server.mjs:1137`, `server.mjs:1140`). `api()` in `app.js` geeft elke `POST` een nieuwe sleutel (`app.js:172`), dus elke klik is een eigen verzoek.
- **Gegevens:** leest en schrijft `instelling` (sleutel `offboarding`); schrijft `audit_event`; via de server een bon in `command_receipt` (`server.mjs:1137-1140`); schrijft in Notion.
- **Toets:** `offboarding/toets.mjs:207-254`, `offboarding/toets.mjs:276-301`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offboarding'`, `zet`, `stuur` | `offboarding/routes.mjs:93`, `offboarding/scherm.js:53`, `offboarding/scherm.js:51` |
