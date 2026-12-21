# KTH-36 De telling van de dashboardkeuze voor de eigenaar

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet naast zijn eigen keuze per rol hoeveel mensen kozen, per bord het aantal en wie; daarbij de opmerkingen met naam.
- **Stand in v1:** aan (`kantoor/dashboardkeuze.mjs:40-47`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`isFitEigenaar`, `kantoor/dashboardkeuze.mjs:40`, `kantoor/dashboardkeuze.mjs:44`); de rijbeveiliging laat de eigenaar alles lezen (`migraties/1326-dashboardkeuze.sql:14`).
- **Schermen:** bovenaan de pagina `/kies` (`kies/scherm.js:2-3`, module home).
- **Routes, functie of taak:** `GET /api/dashboardkeuze` (`kantoor/dashboardkeuze.mjs:38-49`); `telling` (`kantoor/dashboardkeuze.mjs:17-26`).
- **Regels:** per rol het aantal kiezers, per bord 1 tot 15 het aantal en de namen; daarbij de opmerkingen met naam (`kantoor/dashboardkeuze.mjs:17-26`). De rijen worden op naam gesorteerd (`kantoor/dashboardkeuze.mjs:45-46`). Leest in een transactie die alleen leest (`kantoor/dashboardkeuze.mjs:41`).
- **Gegevens:** leest `dashboard_keuze`, `gebruiker`.
- **Toets:** `kantoor/toets-dashboardkeuze.mjs:49-56`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `telling` | `kantoor/dashboardkeuze.mjs:17` |
