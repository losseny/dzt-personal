# HOM-71 De telling van de keuzes voor de eigenaar

**Module:** [Home](../../home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Bovenaan de pagina ziet de eigenaar per rol hoeveel mensen kozen, welk bord hoe vaak, met de namen van de kiezers en hun opmerkingen. Zijn eigen keuze krijgt hij er gewoon bij.
- **Stand in v1:** zoals HOM-69; de route is aan, zonder flag (`kantoor/dashboardkeuze.mjs:40-47`). `[gecontroleerd]`.
- **Wie:** Alleen de eigenaar: `isFitEigenaar` vraagt het recht `cc.eigenaar` en het e-mailadres van de eigenaar (`kantoor/dashboardkeuze.mjs:40`, `fit/routes.mjs:17`). De route geeft het veld `telling` alleen aan hem (`kantoor/dashboardkeuze.mjs:44-47`); zonder dat veld tekent het scherm het blok niet (`kies/scherm.js:86`). De rijbeveiliging laat de eigenaar alle rijen lezen (`migraties/1326-dashboardkeuze.sql:14`).
- **Schermen:** `/kies`.
- **Routes, functie of taak:** Het veld `telling` in `GET /api/dashboardkeuze` (`kantoor/dashboardkeuze.mjs:38-49`; gelezen op `kies/scherm.js:137`); de pure functie `telling` (`kantoor/dashboardkeuze.mjs:17-26`).
- **Regels:**
  - Per rol het aantal kiezers, per bord 1 tot 15 het aantal en de namen; daarbij de opmerkingen met naam; een rij zonder opmerking telt niet bij de opmerkingen (`kantoor/dashboardkeuze.mjs:17-26`).
  - De rijen komen uit `dashboard_keuze` met de naam uit `gebruiker`, gesorteerd op naam (`kantoor/dashboardkeuze.mjs:45-46`). Lezen gebeurt in een transactie die alleen leest (`kantoor/dashboardkeuze.mjs:41`).
  - Het scherm zet de borden op aantal, hoogste eerst; een bord zonder keuze wordt niet getoond (`kies/scherm.js:88`). Na Opslaan wordt de telling opnieuw gelezen als hij er was (`kies/scherm.js:124`).
- **Gegevens:** Leest `dashboard_keuze` en `gebruiker`. De namen van de kiezers zijn gegevens van medewerkers.
- **Toets:** `kantoor/toets-dashboardkeuze.mjs:15-19` (`telling`), `kantoor/toets-dashboardkeuze.mjs:46` (een kiezer ziet geen telling), `kantoor/toets-dashboardkeuze.mjs:49-56` (de telling met namen en na intrekken). Geen toets gevonden voor `kies/`.
- **Zekerheid:** `[gecontroleerd]`; `kantoor/dashboardkeuze.mjs` is op 21 december 2026 helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `tellingBlok` | `kies/scherm.js:85` |
| `telling` | `kantoor/dashboardkeuze.mjs:17` |
| `GET /api/dashboardkeuze` | `kantoor/dashboardkeuze.mjs:38` |
