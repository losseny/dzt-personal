# PRJ-29 Handleidingen bij een taak

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in het taakvenster de best passende procedures uit de kennisbank op de woorden van de taak en zijn omschrijving. Een regel, geen AI; er wordt niets opgeslagen.
- **Stand in v1:** achter de vlaggen `learning` (beginwaarde false, `migraties/961-learning.sql:189`) en `learning.kennis` (`learning/kennis.mjs:20`); staat een van beide uit, dan `aan: false` en geen items (`werk/projecten.mjs:955`).
- **Wie:** wie de taak mag zien (`magStap`, `werk/projecten.mjs:237-242`).
- **Schermen:** Werk, taakvenster, blok Handleidingen; leeg = niets in beeld (`kennisBlok`, `werk/scherm.js:4286-4291`, `werk/scherm.js:4258`).
- **Routes, functie of taak:** `GET /api/projectstappen/:id/kennis` (`werk/projecten.mjs:953-958`), met `kennisVoor` (`werk/support.mjs`).
- **Regels:** de zoektekst is de taak plus de eerste 1500 tekens van de omschrijving (`werk/projecten.mjs:957`). Hoeveel items het geeft, bepaalt `kennisVoor` (het commentaar noemt hooguit 3, `werk/projecten.mjs:950`) `[onbekend]`: niet gelezen.
- **Gegevens:** leest `projectstap`; `kennisVoor` leest de kennisbank.
- **Toets:** geen toets gevonden voor deze route.
- **Zekerheid:** `[gecontroleerd]` voor de route; `kennisVoor` niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectstappen/:id/kennis'`, `kennisVoor` | `werk/projecten.mjs:953`, `werk/support.mjs` |
| `kennisBlok` | `werk/scherm.js:4286` |
