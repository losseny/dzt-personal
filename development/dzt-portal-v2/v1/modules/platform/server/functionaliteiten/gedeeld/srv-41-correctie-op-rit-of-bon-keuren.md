# SRV-41 De keuring voor een correctie op een rit of bon

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één functie in `hulp.mjs` die bepaalt of een beoordelaar een rit of een bon uit een goedgekeurde week mag corrigeren. De routes zelf staan bij de modules ritten-en-reiskosten en declaraties.
- **Stand in v1:** aan.
- **Wie:** `uur.goedkeuren`, nooit op de eigen rit of bon (`hulp.mjs:76`, `hulp.mjs:81`).
- **Schermen:** geen scherm van deze module.
- **Routes, functie of taak:** `corrigeerbaar(c, ik, tabel, id, b)` (`hulp.mjs:69-87`), gebruikt door `ritten.mjs` en `declaraties.mjs`.
- **Regels:**
  - `tabel` is `rit` of `declaratie`, anders 500 (`hulp.mjs:75`).
  - Een reden van 3 tot 300 tekens (`hulp.mjs:77`).
  - De rij wordt vergrendeld gelezen; bestaat hij niet dan 404 (`hulp.mjs:79-80`).
  - De week van die datum moet de status `goedgekeurd` hebben, anders 409 (`hulp.mjs:82-83`).
  - Niet als de rij al een `export_id` heeft en niet als hij op een factuurregel staat die niet vrij is (`hulp.mjs:84-85`).
- **Gegevens:** leest `rit` of `declaratie`, `uur_week`, `factuur_regel`.
- **Toets:** bij de modules ritten-en-reiskosten en declaraties.
- **Zekerheid:** `[gecontroleerd]` voor de functie.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `corrigeerbaar` | `hulp.mjs:74` |
