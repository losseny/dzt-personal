# HOM-71 De telling van de keuzes voor de eigenaar

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Bovenaan de pagina ziet de eigenaar per rol hoeveel mensen kozen, welk bord hoe vaak, met de namen van de kiezers en hun opmerkingen.
- **Stand in v1:** zoals HOM-69. `[gecontroleerd]`.
- **Wie:** Alleen de eigenaar: de route geeft het veld `telling` alleen aan hem (`kantoor/dashboardkeuze.mjs:40-47`); zonder dat veld tekent het scherm het blok niet (`kies/scherm.js:86`).
- **Schermen:** `/kies`.
- **Routes, functie of taak:** Het veld `telling` in `GET /api/dashboardkeuze` (`kies/scherm.js:137`).
- **Regels:** Borden staan op aantal, hoogste eerst; een bord zonder keuze wordt niet getoond (`kies/scherm.js:88`). Na Opslaan wordt de telling opnieuw gelezen als hij er was (`kies/scherm.js:124`).
- **Gegevens:** Leest `dashboard_keuze` met `gebruiker` via de route van het Kantoor. De namen van de kiezers zijn gegevens van medewerkers.
- **Toets:** geen toets gevonden voor `kies/`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `tellingBlok` | `kies/scherm.js:85` |
