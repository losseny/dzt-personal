# CAR-25 Op Gecontroleerd zetten

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de techneut (of de eigenaar) zegt dat de inhoud klopt; daarna kan de eigenaar goedkeuren.
- **Stand in v1:** aan (`care/rapport.mjs:584-593`). `[gecontroleerd]`.
- **Wie:** `magBij` (`care/rapport.mjs:586`).
- **Schermen:** `/carerapport#<id>`, knop Gecontroleerd bij stand `concept` (`care/rapport-scherm.js:153`).
- **Routes, functie of taak:** `POST /api/carerapporten/:id/gecontroleerd` (`care/rapport.mjs:585`).
- **Regels:** alleen bij stand `concept` (409) (`care/rapport.mjs:587`). Vindt de poort iets, dan 422 met de eerste fout (`care/rapport.mjs:588-589`). Zet `gecontroleerd_door` en `gecontroleerd_op` (`care/rapport.mjs:590`). Audit `care.rapport_gecontroleerd` (`care/rapport.mjs:591`). Elke latere wijziging zet het terug op concept (CAR-23).
- **Gegevens:** schrijft `care_rapport`.
- **Toets:** `care/toets-rapport.mjs:166-193`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/carerapporten/:id/gecontroleerd'` | `care/rapport.mjs:585` |
