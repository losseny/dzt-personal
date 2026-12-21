# CAR-04 Doorloopmenu Care-klant maken

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een menu in stappen op het portaal (start en einde, bedrag en factuurklant, uren, contact, techneut en aanspreekvorm, dan een overzicht) dat een Care-contract maakt. Bedrag, periode en factuurklant worden vooraf ingevuld uit de laatste offerte van het project.
- **Stand in v1:** aan (`care.mjs:141-148`, `portaal/portaal.js:1511-1576`, `portaal/portaal.js:2802`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`care.mjs:142`); het scherm alleen met `ik.command` (`portaal/portaal.js:2802`); op het portaal staat `GET /api/carestart/:id` in de lijst van de eigenaar (`server.mjs:300`).
- **Schermen:** portaal, pad `#caremaken/<project>` (`portaal/portaal.js:2802`). Heeft het project al een lopend contract, dan toont het dat met een link naar Care-contracten (`portaal/portaal.js:1514`).
- **Routes, functie of taak:** `GET /api/carestart/:id` (`care.mjs:141`), daarna `POST /api/care` (`portaal/portaal.js:1554`, CAR-02). Functie `uitOfferte` (`care.mjs:111-118`).
- **Regels:** de route geeft het project, de klant, `facturatiemodel`, de laatste uurdatum, het id van een lopend contract, het team (`TEAM`, `werk/kern.mjs:459`) en het voorstel uit de offerte (`care.mjs:143-147`). `uitOfferte` neemt de nieuwste offerte van het project die niet afgewezen of vervallen is; de factuurklant is de klant van die offerte; het bedrag en de periode komen uit de eerste bedragregel van de PDF met "care" en "per jaar", "per kwartaal" of "per maand" in de tekst (`care.mjs:112-117`). Een fout bij het lezen van de PDF geeft geen voorstel (`care.mjs:116`). Het scherm stelt als start de eerste van de volgende maand voor (of vandaag als het de eerste is) en als einde een jaar later; zonder offerte is de periode `jaar` (`portaal/portaal.js:1515-1519`). Elke stap heeft een eigen controle (`portaal/portaal.js:1528-1545`).
- **Gegevens:** leest `project`, `klant`, `uur`, `care_contract`, `offerte` (met `pdf`), `gebruiker`, `rol_permissie`; schrijft via CAR-02.
- **Toets:** geen toets gevonden in de gelezen kopregels `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]`; `leesPdf` in `sales.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/carestart/:id'`, `uitOfferte`, `PER` | `care.mjs:141`, `care.mjs:111`, `care.mjs:110` |
| `careMaken` | `portaal/portaal.js:1511` |
