# CAR-16 Een moment afvinken

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een moment dat open staat of fout ging, zet iemand met de hand op klaar; het verdwijnt dan van Open. Er wordt nooit iets gewist.
- **Stand in v1:** aan (`care.mjs:224-231`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`care.mjs:226`).
- **Schermen:** klantkaart, blok Care-reis, knop Klaar bij een open moment (`app.js:9022-9024`).
- **Routes, functie of taak:** `POST /api/carereis/:id/klaar` (`care.mjs:225`).
- **Regels:** alleen bij stand `open` of `fout`, anders 409 (`care.mjs:227-228`). Zet `klaar_op` en `klaar_door` (`care.mjs:227`). Audit `care.moment_klaar` op het contract met de sleutel (`care.mjs:229`). Het scherm stuurt een Idempotency-Key mee (`app.js:9023`).
- **Gegevens:** schrijft `care_moment`, `audit_event`.
- **Toets:** `care/toets.mjs:147`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/carereis/:id/klaar'` | `care.mjs:225` |
