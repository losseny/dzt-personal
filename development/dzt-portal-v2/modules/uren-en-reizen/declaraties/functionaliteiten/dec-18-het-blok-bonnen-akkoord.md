# DEC-18 Het blok Bonnen: akkoord

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ziet de bonnen die op hem wachten, de bonnen met een besluit die nog in geen verstuurde bundel zitten en de laatste bundels met hun stand.
- **Stand in v1:** aan, alleen voor de eigenaar; voor ieder ander geeft de route 404 en blijft het blok weg (`declaraties/bundel.mjs:208-210`, `ritten/schermen.js:106-108`).
- **Wie:** de eigenaar: `cc.eigenaar`, het vaste e-mailadres en geen agent-account (`declaraties/bundel.mjs:210`).
- **Schermen:** Ritten en bonnen, onder de tabel Bonnen (`ritten/schermen.js:143`, `ritten/schermen.js:151-173`). Dat scherm staat in Command (`app.js:1958-1961`) en in de Uren-app (`urenapp/urenapp.js:1621-1623`); op het portaal gaat Command `#ritten` naar `/urenapp#ritten` (`app.js:121`).
- **Routes, functie of taak:** `GET /api/bonakkoord` (`declaraties/bundel.mjs:212-222`).
- **Regels:**
  - De lijst: bonnen op `wacht` en bonnen met een ander besluit die niet in een bundel buiten de schaduw zitten; `wacht` eerst; hooguit 300 (`declaraties/bundel.mjs:217`).
  - Per bon: medewerker, datum, soort, omschrijving, bedrag, btw, stand, of er een bestand is en of hij in een bundel zit (`declaraties/bundel.mjs:214-215`).
  - De bundels: maand, ontvanger, deel, aantal bonnen, stand en laatste wijziging; hooguit 24 rijen (`declaraties/bundel.mjs:219-220`).
  - Ook de schakelaar en de grens gaan mee (`declaraties/bundel.mjs:221`); het scherm noemt de grens en zegt het als de bundel uit staat (`ritten/schermen.js:167-168`).
  - Knoppen per rij: bij `wacht` Akkoord en Afwijzen; bij een besluit Ongedaan en bij `auto` ook Afwijzen; in een bundel geen knop (`ritten/schermen.js:162-163`).
  - Het scherm vraagt de route alleen met `rit.overzicht` (`ritten/schermen.js:108`).
  - Op `uren.dztechnologies.dev` staat de route niet in `UREN_PAD` (`server.mjs:239`); op het portaal komt alleen de eigenaar erbij (`server.mjs:1550`).
- **Gegevens:** leest `declaratie`, `gebruiker`, `declaratie_bundel`, `instelling`.
- **Toets:** `declaraties/toets.mjs:93-97`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakBonAkkoordRoutes`, `alleenEigenaar` | `declaraties/bundel.mjs:209-210` |
| `GET /api/bonakkoord` | `declaraties/bundel.mjs:212` |
| `akkoordKaart` | `ritten/schermen.js:151` |
