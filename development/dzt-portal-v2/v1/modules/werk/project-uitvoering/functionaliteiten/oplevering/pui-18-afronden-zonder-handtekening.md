# PUI-18 Afronden zonder handtekening

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar legt de oplevering vast zonder handtekening van de klant; het rapport zegt dat de klant niet tekende.
- **Stand in v1:** per project; alleen de eigenaar (`oplevering/oplevering.mjs:389`). `[gecontroleerd]`.
- **Wie:** de eigenaar; ieder ander 404 (`oplevering/oplevering.mjs:208`, `oplevering/oplevering.mjs:389`).
- **Schermen:** knop Afronden zonder handtekening op `/oplevering`, alleen voor de eigenaar, met een bevestiging (`oplevering/scherm.js:164-179`).
- **Routes, functie of taak:** `POST /api/oplevering/:id/afronden` (`oplevering/oplevering.mjs:388-393`) met `vastleggen` zonder naam en handtekening.
- **Regels:**
  - Dezelfde eisen als tekenen: stand gelijk, minstens één punt, elk punt een uitkomst (`oplevering/oplevering.mjs:241-249`).
  - Naam en handtekening blijven leeg; tijd, wie opleverde en de `snapshot` zijn er altijd (`migraties/1289-oplevering-zonder-handtekening.sql:5-7`).
  - Het rapport toont Opgeleverd op, Opgeleverd door en de zin dat de klant niet tekende (`oplevering/oplevering.mjs:131-134`).
  - Audit `oplevering.afgerond` (`oplevering/oplevering.mjs:264`). Daarna kan de eigenaar uitnodigen voor het online akkoord (PUI-24).
- **Gegevens:** zoals PUI-17.
- **Toets:** `oplevering/toets.mjs:55` (puur), `oplevering/toets.mjs:246`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/oplevering/:id/afronden'`, `isEigenaar` | `oplevering/oplevering.mjs:388`, `oplevering/oplevering.mjs:208` |
