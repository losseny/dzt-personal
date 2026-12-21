# ZOE-35 Een todo aan een project hangen

**Module:** [Zoeken en inbox](../../zoeken-en-inbox.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de gebruiker maakt van een todo een projecttaak op zijn eigen naam. De todo verdwijnt daarna van zijn lijst.
- **Stand in v1:** achter de flag `werk` (beginwaarde uit, `migraties/1020-werk.sql:135`) en het recht `werk.gebruiken` (`eigentodo/routes.mjs:55`).
- **Wie:** de eigen kring met het recht `werk.gebruiken`; alleen de eigen todo (`eigentodo/routes.mjs:54-57`).
- **Schermen:** de knop Project in een regel van het paneel Mijn todo's op Home, met een keuzelijst van projecten en de knoppen Hang aan en Annuleer (`portaal/portaal.js:978-989`, `portaal/portaal.js:1000`).
- **Routes, functie of taak:** `POST /api/eigentodo/:id/project` met `{ project_id }` (`eigentodo/routes.mjs:53-70`).
- **Regels:**
  - Zonder het recht of met de flag uit: 404 (`eigentodo/routes.mjs:55`).
  - `project_id` moet een geldig id zijn, anders 400 "project ontbreekt" (`eigentodo/routes.mjs:56`).
  - Een afgevinkte todo: 409 "deze todo is al af" (`eigentodo/routes.mjs:58`).
  - Het project wordt met een rijslot gelezen; bestaat het niet: 404; is het afgerond: 409 "het project is afgerond" (`eigentodo/routes.mjs:59-61`).
  - De route controleert niet of de gebruiker aan het project is gekoppeld (`eigentodo/routes.mjs:55-61`).
  - De taak komt zonder fase in het project; het nummer is het hoogste nummer van de taken zonder fase plus één. Boven 999: 409 "dit project heeft al te veel taken" (`eigentodo/routes.mjs:62-63`).
  - De projecttaak krijgt de tekst en de deadline van de todo, de bron `hand` en de gebruiker als `toegewezen_aan` (`eigentodo/routes.mjs:64-65`).
  - `project.row_version` gaat één omhoog (`eigentodo/routes.mjs:66`).
  - De todo wordt gewist (`eigentodo/routes.mjs:67`).
  - Audit: de actie `eigentodo.project` op `projectstap` met alleen het id van het project, nooit de tekst (`eigentodo/routes.mjs:68`, `eigentodo/routes.mjs:5`).
  - Het antwoord is `{ project_id, stap_id }`; het scherm toont "Staat nu als taak op je naam in het project." met een link naar de taak (`eigentodo/routes.mjs:69`, `portaal/portaal.js:985`).
  - De trigger `projectstap_inbox` meldt deze taak niet aan de gebruiker zelf, omdat hij de wijziging zelf deed ([ZOE-15](../inbox/zoe-15-een-melding-maken-inbox-meld.md)).
  - Het scherm haalt de lijst van projecten bij elke klik opnieuw uit `GET /api/werkprojecten` (module Werk) (`portaal/portaal.js:979-980`).
- **Gegevens:** leest en wist `eigen_todo`; leest en wijzigt `project`; schrijft `projectstap` en `audit_event`.
- **Toets:** `eigentodo/toets.mjs` (regels 57-71).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `POST /api/eigentodo/:id/project` | `eigentodo/routes.mjs:53` |
| Nummer van de nieuwe taak | `eigentodo/routes.mjs:62` |
| Aanmaken van de projecttaak | `eigentodo/routes.mjs:64-65` |
| Audit | `eigentodo/routes.mjs:68` |
| `aanProject` in het scherm | `portaal/portaal.js:978` |
