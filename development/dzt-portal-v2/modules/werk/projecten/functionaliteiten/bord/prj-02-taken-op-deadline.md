# PRJ-02 Taken op deadline (Nu bezig)

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** onder het bord een lijst van projecttaken over alle lopende projecten: wat bezig is of wacht, plus wat te doen is met prioriteit Urgent of Hoog of een datum binnen zeven dagen. Per taak bij wie hij ligt, prioriteit, deadline en of hij wacht. Bovenaan één regel per project met zijn blokkades.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:175`).
- **Wie:** `werk.gebruiken`; een partner alleen de taken van zijn projecten (`werk/projecten.mjs:312`, `werk/projecten.mjs:331`).
- **Schermen:** Werk, `#projecten`, kaart Taken op deadline (`nuBezigKaart`, `werk/scherm.js:1877-1911`). Een tik opent de taak in zijn project (`werk/scherm.js:1879`).
- **Routes, functie of taak:** `GET /api/werkprojecten`, het deel `bezig` (`werk/projecten.mjs:305-314`, `werk/projecten.mjs:331`).
- **Regels:**
  - De selectie: projecten die niet afgerond zijn; status `bezig` of `wacht`, of `todo` met prioriteit 1 of 2 of een deadline tot zeven dagen na vandaag; hooguit 60 rijen (`werk/projecten.mjs:312-313`).
  - Bij wie een taak ligt komt uit `ligtBij` en de volgorde uit `urgentieSort` (`werk/kern.mjs:324`, `werk/kern.mjs:339`).
  - Het scherm sorteert op deadline (zonder datum achteraan), dan prioriteit en toont eerst acht met een knop Toon alle (`werk/scherm.js:1898`, `werk/scherm.js:1905-1906`). Filterchips per soort (`werk/scherm.js:1893-1902`).
- **Gegevens:** leest `projectstap`, `project`, `klant`, `gebruiker`, `projectfase`.
- **Toets:** `werk/toets.mjs:60` (bij wie een taak ligt en de volgorde op urgentie).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| query `bz`, `urgentieSort`, `ligtBij` | `werk/projecten.mjs:308-313`, `werk/kern.mjs:339`, `werk/kern.mjs:324` |
| `nuBezigKaart` | `werk/scherm.js:1877` |
