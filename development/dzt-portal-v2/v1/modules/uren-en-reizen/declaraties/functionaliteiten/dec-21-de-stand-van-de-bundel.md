# DEC-21 De stand van de bundel per verloningsmaand

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor de verloningsmaand bepaalt het portaal of de bundel klaar is om te gaan en welke bonnen erin komen. De periode loopt van de 17e van de vorige maand tot en met de 16e.
- **Stand in v1:** aan; geen scherm (`declaraties/bundel.mjs:75-87`).
- **Wie:** het systeem, in de ronde (DEC-23).
- **Schermen:** geen scherm; de reden staat in de dagmail (DEC-20).
- **Routes, functie of taak:** `bundelStand` (`declaraties/bundel.mjs:75`); de maand komt uit `teMaken` van de payroll (`declaraties/bundel.mjs:151`, `payroll/payroll.mjs:43-46`).
- **Regels:**
  - De maand is de huidige vanaf de 17e, daarvoor de vorige (`payroll/payroll.mjs:44`). Alleen als de periode op of na `VANAF` begint (`declaraties/bundel.mjs:152`).
  - Mee doen: privébonnen van medewerkers (niet de eigenaar), vanaf `VANAF` tot en met de 16e van de maand, die nog in geen bundel buiten de schaduw zitten (`declaraties/bundel.mjs:76-78`, `declaraties/bundel.mjs:33`).
  - Open en dus wachten: een concept, een bon zonder besluit (bijvoorbeeld in een week die nog niet is ingediend) of een bon op `wacht` (`declaraties/bundel.mjs:80-84`).
  - Klaar als niets open is (`declaraties/bundel.mjs:85`).
  - In de bundel: alleen `auto` en `akkoord`; afgewezen gaat niet mee (`declaraties/bundel.mjs:86`).
  - Een bon met een datum van voor de periode die nog in geen bundel zat, telt ook mee (de query heeft alleen een ondergrens `VANAF`) (`declaraties/bundel.mjs:77`).
- **Gegevens:** leest `declaratie`, `gebruiker`, `declaratie_bundel`.
- **Toets:** `declaraties/toets.mjs:77` (een bon op wacht houdt de bundel tegen), `declaraties/toets.mjs:150` (alleen wat nog in geen bundel zat).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bundelStand` | `declaraties/bundel.mjs:75` |
| `teMaken`, `periodeVan` | `payroll/payroll.mjs:43`, `payroll/payroll.mjs:48` |
