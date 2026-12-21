# ORD-31 De PDF van een inkooporder openen

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de PDF van een PO, uit de tabel, als bestand met de naam van het nummer in kleine letters.
- **Stand in v1:** achter de flag `werk`, beginwaarde false (`inkooporder/inkooporder.mjs:119`, `migraties/1020-werk.sql:135`). `[gecontroleerd]`.
- **Wie:** het team, zoals ORD-27. Ook als de PO is ingetrokken.
- **Schermen:** de link op het nummer in `/inkooporder` (`inkooporder/scherm.js:7`); de link in Orders, doorgestreept bij een ingetrokken PO (`orders/scherm.js:116`).
- **Routes, functie of taak:** `GET /api/inkooporder/:id/pdf` (`inkooporder/inkooporder.mjs:223-228`).
- **Regels:** onbekend 404 (`inkooporder/inkooporder.mjs:226`); de PDF komt uit `inkooporder.pdf`, niet uit Drive (`inkooporder/inkooporder.mjs:225-227`).
- **Gegevens:** leest `inkooporder`.
- **Toets:** geen eigen blok gevonden in de kopregels van `inkooporder/toets.mjs`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/inkooporder/:id/pdf'` | `inkooporder/inkooporder.mjs:223` |
