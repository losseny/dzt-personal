# KTM-19 Daglimiet en teller

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het Kantoor doet hooguit 50 modelaanroepen per dag, alle medewerkers en de Board samen. Het scherm toont hoeveel er vandaag gebruikt zijn.
- **Stand in v1:** aan. `[gecontroleerd]`
- **Wie:** de motor.
- **Schermen:** de regel onder elk gesprek en de tekst in het invoerveld (`app.js:10548`, `app.js:10560`).
- **Routes, functie of taak:** `GET /api/kantoor`, veld `teller` (`kantoor/routes.mjs:458`, `kantoor/routes.mjs:489`); in `kantoorTik` (`kantoor/motor.mjs:871-880`, `kantoor/motor.mjs:922`).
- **Regels:** `DAGLIMIET` = 50 (`kantoor/kern.mjs:228`), per dag in Amsterdamse tijd (`kantoor/motor.mjs:871`). Telt: elke chat- en Board-aanroep (`kantoor/motor.mjs:922-925`), bij Zoek uit ook de neutrale vraag en het onderzoek (`kantoor/motor.mjs:271`, `kantoor/motor.mjs:276`), het meekijken bij een nieuwe mail (`kantoor/motor.mjs:540`), een conceptofferte en een prijsaanvraag (`kantoor/motor.mjs:839-840`, `kantoor/motor.mjs:861`). Telt niet: het AI-concept van DZT Mail (`kantoor/motor.mjs:819`), de dagzin en de actiepunten uit notities (`kantoor/routes.mjs:110`, `kantoor/routes.mjs:307`). Op de grens krijgt de vraag een vaste zin en gaat uit de wachtrij (`kantoor/motor.mjs:873-879`).
- **Gegevens:** schrijft en leest `kantoor_teller`.
- **Toets:** `kantoor/toets.mjs:391`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `DAGLIMIET`, grens in `kantoorTik`, `tel` | `kantoor/kern.mjs:228`, `kantoor/motor.mjs:873`, `kantoor/motor.mjs:922` |
