# CMD-12 Schermen doorsturen naar hun plek in het portaal

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** draait Command op het portaal, dan opent een scherm dat het portaal zelf heeft daar en niet in Command. Ook de links in het
  menu wijzen meteen naar die plek.
- **Stand in v1:** aan op `portal.dztechnologies.dev`, of lokaal met `localStorage` `dzt-portaal` = `1` (`app.js:111`). Op app. niet:
  `naarPortaal` geeft daar `null` (`app.js:115`).
- **Wie:** iedereen die Command op het portaal opent; dat is alleen de eigenaar ([CMD-14](cmd-14-command-als-module-op-command.md)).
- **Schermen:** geen eigen scherm.
- **Routes, functie of taak:** `portaalPlek` (`app.js:117-122`), `naarPortaal` (`app.js:115`), gebruikt in `toon` (`app.js:389-390`) en
  `menu` (`app.js:281`, `app.js:296`).
- **Regels:** de tabel staat vast in de code (`app.js:117-122`):
  - `vandaag`, `open`, `alles`, `dagbeeld`, `jedag`, `scherm`, `ketens`, `triage` naar `/`;
  - de schermen in `SALES_HASH` (`offertes`, `offerte`, `calculatie`, `orders`, `facturen`, `factuur`, `inkoop`, `geld`) naar
    `/sales#…` (`app.js:114`);
  - `concepten`, `concept` en `kantoor` naar `/#concepten`; `notities`, `notitie`, `voorbereiden` naar `/#notities`;
  - `opvolgen` naar `/salesapp#vandaag`, `team` naar `/#team`, `uren` naar `/urenapp`, `ritten` en `ritnalopen` naar `/urenapp#…`,
    `klanten` naar `/werk#klanten`, `beoordelen` en `overzicht` naar `/urenapp#rapport`.
  - Wat er niet in staat, blijft in Command op `/command` (bijvoorbeeld `klant`, `mail`, `instellingen`, `fit`).
  - Het doorsturen gebruikt `location.replace`, dus geen stap terug in de geschiedenis (`app.js:390`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden voor `portaalPlek`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `opPortaal` | `app.js:111` |
| `SALES_HASH`, `naarPortaal`, `portaalPlek` | `app.js:114-122` |
| Gebruik in `toon` | `app.js:389-390` |
