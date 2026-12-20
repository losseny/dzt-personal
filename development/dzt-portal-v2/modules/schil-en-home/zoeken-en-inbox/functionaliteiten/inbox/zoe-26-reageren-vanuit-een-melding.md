# ZOE-26 Reageren vanuit een melding

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een melding over een taak of ticket kan de gebruiker in de regel zelf een opmerking plaatsen. Bij een ticket kan hij het daarbij ook op naam van een collega zetten met een deadline. Typt hij een @, dan biedt het veld passende voornamen aan.
- **Stand in v1:** aan.
- **Wie:** wie het belletje heeft; de routes van Werk beslissen wie mag reageren en wie mag wijzigen (`inbox/inbox.js:179`, `inbox/inbox.js:189-191`).
- **Schermen:** de knop Reageer in een regel van het venster (`inbox/inbox.js:186`).
- **Routes, functie of taak:** `acties(x, li)` (`inbox/inbox.js:183-246`). Het scherm roept routes van de module Werk aan: `POST /api/projectstappen/:id/opmerkingen` of `POST /api/werk/:id/opmerking` (`inbox/inbox.js:185`, `inbox/inbox.js:218`), `GET /api/werk/:id` (`inbox/inbox.js:205`) en `PUT /api/werk/:id` (`inbox/inbox.js:217`). Daarna `POST /api/inbox` met het id (`inbox/inbox.js:219`).
- **Regels:**
  - De knop staat er alleen als de route een taak of item uit de sleutel kon afleiden (`stap_id` of `item_id`) en de status niet `klaar`, `geannuleerd` of `dubbel` is (`inbox/inbox.js:185-186`).
  - Het tekstveld neemt hooguit 4000 tekens aan (`inbox/inbox.js:188`).
  - Namen na een @: het scherm toont hooguit zes collega's uit de teamlijst van het ticket waarvan de voornaam met de getypte letters begint; een tik vult de voornaam in. Wie gemeld wordt, beslist de server (`inbox/inbox.js:189-190`, `inbox/inbox.js:197-203`).
  - De teamlijst komt uit `GET /api/werk/:id` en is er dus alleen bij een ticket of item, niet bij een projecttaak (`inbox/inbox.js:205-206`).
  - Op naam met deadline: alleen bij een item zonder projecttaak en alleen als het antwoord een teamlijst bevat (`inbox/inbox.js:205-209`).
  - Plaats doet niets als er geen tekst is en niets is gewijzigd (`inbox/inbox.js:214`).
  - Is de naam of de deadline gewijzigd, dan gaat eerst de wijziging met de `row_version` van het gelezen item, daarna de opmerking (`inbox/inbox.js:212-218`).
  - Na het plaatsen gaat de melding op gelezen als hij ongelezen was; de melding toont wat er is gedaan en aan wie het gemeld is (`inbox/inbox.js:219-222`).
  - Bij 404: "Reageren kan hier niet; open de taak." (`inbox/inbox.js:223`).
- **Gegevens:** geen eigen opslag; de schrijfacties lopen via de routes van Werk.
- **Toets:** geen toets gevonden voor dit scherm.
- **Zekerheid:** `[gecontroleerd]` voor dit bestand. Wat de routes van Werk afdwingen, is hier niet nagelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `acties` | `inbox/inbox.js:183` |
| Reageer en het reactieveld | `inbox/inbox.js:186-228` |
| `toonNamen` | `inbox/inbox.js:197` |
| Knop Plaats | `inbox/inbox.js:211-224` |
