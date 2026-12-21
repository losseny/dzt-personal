# Facturen: offline en toestellen

**Module:** [Facturen](facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Lezen offline in Command.** Na het klaarzetten haalt Command met `factuur.lezen` de lijst `/api/facturen` op (`app.js:5288`) en daarna de details van de 25 nieuwste facturen, zodat ze offline te openen zijn (`app.js:5309-5313`). Hooguit eens per 10 minuten (`app.js:5298`). `[gecontroleerd]`
- **Niet op het portaal.** Command op het portaal bewaart niets in de opslag van de browser (`app.js:109-111`). `[gecontroleerd]` voor het commentaar; hoe dat in de opslag wordt afgedwongen is niet nagelezen `[onbekend]`.
- **Geen wachtrij.** Schrijvende factuurroutes staan niet in de wachtrij van Command (`WACHTBAAR`, `app.js:5096`); offline kan een factuur dus niet worden gemaakt of gewijzigd. `[gecontroleerd]`
- **Geen botsingsregel nodig voor de wachtrij.** Online voorkomt `row_version` dat twee mensen hetzelfde concept tegelijk overschrijven (`facturen.mjs:405-406`). `[gecontroleerd]`
