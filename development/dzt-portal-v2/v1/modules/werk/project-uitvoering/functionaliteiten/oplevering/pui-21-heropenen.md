# PUI-21 Heropenen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet een getekende of afgeronde oplevering weer open; de punten zijn weer te wijzigen.
- **Stand in v1:** per project; alleen de eigenaar. `[gecontroleerd]`.
- **Wie:** de eigenaar; ieder ander 404 (`oplevering/oplevering.mjs:396`).
- **Schermen:** knop Heropenen in het vak Ondertekend of Afgerond, met een bevestiging (`oplevering/scherm.js:126-129`).
- **Routes, functie of taak:** `POST /api/oplevering/:id/heropen` (`oplevering/oplevering.mjs:395-403`).
- **Regels:**
  - Alleen als hij vastligt, anders 409 (`oplevering/oplevering.mjs:398`).
  - Tijd, naam, namens, handtekening, wie opleverde, `snapshot` en het document gaan van de oplevering af; het document zelf blijft in Reports (`oplevering/oplevering.mjs:399`, commentaar `oplevering/oplevering.mjs:394`).
  - Open uitnodigingen voor het online akkoord vervallen (`oplevering/oplevering.mjs:400`).
  - Audit `oplevering.heropend` met het document (`oplevering/oplevering.mjs:401`).
- **Gegevens:** schrijft `oplevering`, `oplevering_uitnodiging`.
- **Toets:** `oplevering/toets.mjs:230`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/oplevering/:id/heropen'` | `oplevering/oplevering.mjs:395` |
