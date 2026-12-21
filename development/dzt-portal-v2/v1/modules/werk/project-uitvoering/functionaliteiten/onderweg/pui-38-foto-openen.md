# PUI-38 De foto van Binnen openen

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de foto van een binnengekomen pakket bekijken.
- **Stand in v1:** achter de flag `werk` (false). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` of `werk.eigen` (`ontvangst/ontvangst.mjs:221`).
- **Schermen:** de foto bij een pakket in Binnen, groot te openen (`ontvangst/scherm.js:78-79`).
- **Routes, functie of taak:** `GET /api/ontvangst/:id/foto` (`ontvangst/ontvangst.mjs:220-225`).
- **Regels:** alleen een rij met stand `binnen` en een foto; de browser mag hem 86400 seconden privé bewaren (`ontvangst/ontvangst.mjs:222-224`).
- **Gegevens:** leest `ontvangst`.
- **Toets:** `ontvangst/toets.mjs:117`; na Ongedaan 404 (`ontvangst/toets.mjs:138`); een licentie zonder foto 404 (`ontvangst/toets.mjs:145`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/ontvangst/:id/foto'` | `ontvangst/ontvangst.mjs:220` |
