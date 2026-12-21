# PUI-36 Binnen ongedaan maken

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie afvinkte of de eigenaar zet een pakket binnen 7 dagen terug op onderweg; de inkoopregel gaat terug naar zijn vorige status en de foto gaat weg.
- **Stand in v1:** achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** wie afvinkte of de eigenaar; ieder ander 404 (`ontvangst/ontvangst.mjs:195`).
- **Schermen:** link Ongedaan bij een pakket in Binnen, met een bevestiging, alleen binnen de termijn (`ontvangst/scherm.js:80-83`).
- **Routes, functie of taak:** `POST /api/ontvangst/:id/ongedaan` (`ontvangst/ontvangst.mjs:192-202`).
- **Regels:**
  - Alleen een rij met stand `binnen`, vergrendeld (`ontvangst/ontvangst.mjs:194`).
  - Hooguit 7 dagen na het afvinken, anders 409 (`ontvangst/ontvangst.mjs:24`, `ontvangst/ontvangst.mjs:196`).
  - Stand `onderweg`; binnen, door, foto, opmerking en gemeld worden leeg (`ontvangst/ontvangst.mjs:197`).
  - De regel gaat terug naar `van_status`, alleen als hij nog op 5 staat (`ontvangst/ontvangst.mjs:198-199`).
  - Audit `ontvangst.ongedaan` (`ontvangst/ontvangst.mjs:200`).
- **Gegevens:** schrijft `ontvangst`, `projectstap`.
- **Toets:** `ontvangst/toets.mjs:134`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/ontvangst/:id/ongedaan'`, `ONGEDAAN_DAGEN` | `ontvangst/ontvangst.mjs:192`, `ontvangst/ontvangst.mjs:24` |
