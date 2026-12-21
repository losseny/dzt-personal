# SVC-19 Bulkacties

**Module:** [Service](../../service.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** gekozen tickets in één keer op een status, een eigenaar of een prioriteit zetten, of een label erbij. Daarna 10 seconden Ongedaan, dat per ticket de oude waarde terugzet.
- **Stand in v1:** achter `werk` en `werk.schrijver` (`werk/routes.mjs:482`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`.
- **Schermen:** Kiezen op Tickets met de balk Status, Wie, Prioriteit en Label (`werk/scherm.js:486`, `werk/scherm.js:602-634`); Overdragen aan in Wie doet wat (SVC-45, `werk/scherm.js:3355-3371`).
- **Routes, functie of taak:** `POST /api/werkbulk` (`werk/routes.mjs:481-504`), per item `wijzig()`.
- **Regels:** 1 tot 50 items, elk met id en `row_version`, geen dubbele (`werk/routes.mjs:484-485`). Een status, eigenaar, prioriteit of label (`werk/routes.mjs:486-488`). Per item een eigen savepoint: een item dat niet mag of net gewijzigd is, mislukt alleen zelf; een onverwachte fout breekt alles af (`werk/routes.mjs:491-502`). Vergrendelen op volgorde van id (`werk/routes.mjs:490-491`). Het antwoord geeft per item gelukt of de fout (`werk/routes.mjs:503`). De audit krijgt `bulk: true` (`werk/routes.mjs:243`). Het scherm biedt geen dichte status aan (sluiten per ticket met de sluitopmerking) en kiest niets vooraf behalve Niemand bij Wie (`werk/scherm.js:610`, `werk/scherm.js:614-615`).
- **Gegevens:** schrijft `werkitem`, `werkbericht`.
- **Toets:** `werk/toets-b.mjs` (bulkacties).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/werkbulk'` | `werk/routes.mjs:481` |
| `bulkBalk`, `bulkBlad` | `werk/scherm.js:602`, `werk/scherm.js:608` |
