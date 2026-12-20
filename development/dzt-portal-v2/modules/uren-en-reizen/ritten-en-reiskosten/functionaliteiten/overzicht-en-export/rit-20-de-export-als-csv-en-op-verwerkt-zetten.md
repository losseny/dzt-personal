# RIT-20 De export als CSV en op verwerkt zetten

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gemaakte batch downloaden als CSV (opnieuw opgebouwd uit de vastgelegde gegevens) en hem op verwerkt zetten als de salarisadministratie hem heeft.
- **Stand in v1:** aan; geen flag (`ritten.mjs:343-366`).
- **Wie:** `rit.export` (`ritten.mjs:344`, `ritten.mjs:361`).
- **Schermen:** Ritten en bonnen, de lijst batches met CSV en Verwerkt (`ritten/schermen.js:221-227`).
- **Routes, functie of taak:** `GET /api/ritexport/:id/csv` (`ritten.mjs:343`), `POST /api/ritexport/:id/verwerkt` (`ritten.mjs:360`).
- **Regels:**
  - De CSV bevat per rit en per bon: medewerker, e-mail, datum, waarheen of omschrijving, vervoer of soort bon, km, tarief per km, km-vergoeding, privé voorgeschoten en te vergoeden (`ritten.mjs:345-356`).
  - Zonder regels: 404 (`ritten.mjs:350`).
  - Bedragen met een komma als decimaalteken; km met één decimaal (`ritten.mjs:351`, `ritten.mjs:354`).
  - Een cel met `"`, `;` of een regeleinde komt tussen aanhalingstekens; een cel die begint met `=`, `+`, `-` of `@` krijgt een apostrof ervoor (`ritten.mjs:352`).
  - Puntkomma als scheidingsteken, BOM vooraan, CRLF, bestandsnaam `ritten-export-<id>.csv` (`ritten.mjs:357-358`).
  - Verwerkt kan één keer; een tweede keer of een onbekende batch geeft 409 (`ritten.mjs:362-363`).
  - Audit `rit.export_verwerkt` (`ritten.mjs:364`).
- **Gegevens:** leest `rit`, `declaratie`, `gebruiker`; schrijft `rit_export` (`verwerkt_op`, `verwerkt_door`).
- **Toets:** `toets.mjs:2109-2112`; `toets.mjs:2170` (bon in de CSV).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/ritexport/:id/csv'`, `cel`, `nl`, `'POST /api/ritexport/:id/verwerkt'` | `ritten.mjs:343`, `ritten.mjs:352`, `ritten.mjs:351`, `ritten.mjs:360` |
