# DEC-06 Een parkeerbon aan een rit koppelen

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een parkeerbon wijst naar een eigen rit met een auto in dezelfde week. Dat kan bij het inleveren (vanuit het ritvenster) of achteraf (koppelen of loskoppelen).
- **Stand in v1:** aan; geen flag (`declaraties.mjs:65-72`, `declaraties.mjs:112-120`).
- **Wie:** `decl.eigen`, alleen de eigen bon en de eigen rit (`declaraties.mjs:60`, `declaraties.mjs:69`).
- **Schermen:** het ritvenster in Command: parkeerbonnen van de week kiezen en na Opslaan koppelen of loskoppelen, of na Opslaan een nieuwe parkeerbon met de rit ingevuld (`app.js:1814-1834`, `app.js:1863-1870`). De Uren-app biedt dit niet aan `[gecontroleerd]` (geen `rit_id` in `urenapp/urenapp.js:253-256`).
- **Routes, functie of taak:** `POST /api/declaraties` met `rit_id` (`declaraties.mjs:86`); `POST /api/declaraties/:id/rit` (`declaraties.mjs:113`); `ritVoorBon` (`declaraties.mjs:66-72`).
- **Regels:**
  - Alleen soort `parkeren` (`declaraties.mjs:67`); de database dwingt dat ook af (`migraties/028-rit-parkeerbon.sql:5`).
  - De rit is van dezelfde persoon, in dezelfde week en met vervoer uit `MET_AUTO` (`eigen_auto`, `zaak_auto`, `huurauto`), anders 404 (`declaraties.mjs:69-71`, `ritten.mjs:46`).
  - Achteraf koppelen vraagt `row_version`, een open week en een bon buiten de bundel (`declaraties.mjs:114-115`); `rit_id` leeg maakt los (`declaraties.mjs:117`). Logboek `declaratie.rit` (`declaraties.mjs:118`).
  - Wordt de rit verwijderd, dan wordt `rit_id` leeg (`migraties/028-rit-parkeerbon.sql:4`).
  - In het ritvenster wordt alleen met verbinding gekoppeld; een fout wordt als melding getoond (`app.js:1863-1867`).
  - Het loskoppelen bij ander vervoer doet de module Ritten en reiskosten (RIT-08).
- **Gegevens:** schrijft `declaratie.rit_id`; leest `rit`.
- **Toets:** `toets.mjs:2235` en de regels daarna tot `toets.mjs:2269` (alleen parkeerbon, koppelen, los bij andere soort).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ritVoorBon` | `declaraties.mjs:66-72` |
| `POST /api/declaraties/:id/rit` | `declaraties.mjs:113-120` |
| Parkeervak in het ritvenster | `app.js:1814-1834`, `app.js:1863-1870` |
