# HOM-70 De eigen keuze van borden opslaan of intrekken

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Per bord de knop Deze wil ik; een balk onderaan toont de keuze per rol, een veld voor een opmerking en de knop Opslaan.
- **Stand in v1:** zoals HOM-69. `[gecontroleerd]`.
- **Wie:** Wie `POST /api/dashboardkeuze` mag doen.
- **Schermen:** `/kies`.
- **Routes, functie of taak:** `POST /api/dashboardkeuze` met `{ rol, borden, opmerking }` (`kies/scherm.js:122`; de route staat in `kantoor/dashboardkeuze.mjs:51`).
- **Regels:** Opslaan gaat per rol: alleen de rol van de open tab wordt verstuurd (`kies/scherm.js:122`). Een lege keuze trekt de keuze voor die rol in; het scherm meldt dat (`kies/scherm.js:123`, `kantoor/dashboardkeuze.mjs:50`). De opmerking is hooguit 500 tekens in het veld (`kies/scherm.js:109`). De knop is uit zolang het verzoek loopt (`kies/scherm.js:120`, `kies/scherm.js:125`). De eerder bewaarde keuze wordt bij het laden teruggezet (`kies/scherm.js:137-138`).
- **Gegevens:** Schrijft `dashboard_keuze` via de route van het Kantoor.
- **Toets:** geen toets gevonden voor `kies/`.
- **Zekerheid:** `[gecontroleerd]`; van `kantoor/dashboardkeuze.mjs` zijn alleen de regels 36-60 gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bewaar`, `balk`, `gekozen`, `opm` | `kies/scherm.js:119`, `kies/scherm.js:105`, `kies/scherm.js:44` |
