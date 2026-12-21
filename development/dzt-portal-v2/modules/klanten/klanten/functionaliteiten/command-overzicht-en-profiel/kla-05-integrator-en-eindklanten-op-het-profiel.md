# KLA-05 Integrator en eindklanten op het profiel

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een klant die via een integrator loopt, toont die integrator; een integrator krijgt per eindklant een eigen sectie met diens projecten, Care, offertes en rapporten, gevolgd door zijn eigen projecten.
- **Stand in v1:** aan, zonder flag (`klanten/routes.mjs:281-290`, `klanten/routes.mjs:335-337`). `[gecontroleerd]`.
- **Wie:** zoals KLA-02, met dezelfde rechten per onderdeel voor de eindklanten (`klanten/routes.mjs:335-336`).
- **Schermen:** Command `#klant/<id>`: Loopt via (`app.js:9124`), de regel Eindklanten (`app.js:9148`), een sectie per eindklant (`eindSectie`, `app.js:9096-9100`, `app.js:9153-9154`), via-integrator per project (`app.js:9074`). In het overzicht `via` en het aantal eindklanten (`app.js:8867`).
- **Routes, functie of taak:** onderdeel van `GET /api/klanten/:id` (`klanten/routes.mjs:276`) en `GET /api/klanten` (`klanten/routes.mjs:245`, `klanten/routes.mjs:264`). Het instellen van de integrator staat in KLA-17.
- **Regels:** een eindklant is een klant met `via_klant_id` op deze klant, of de klant van een project met `project.via_klant_id` op deze klant (`klanten/routes.mjs:284-286`); offertes, Care en rapporten van eindklanten komen in dezelfde leesronde mee (`klanten/routes.mjs:289-302`); per eindklant hetzelfde pakket (`klanten/routes.mjs:335-337`, `klanten/routes.mjs:364-365`); een Notion-project dat aan een project van een eindklant hangt, staat niet nog eens als los Notion-project bij de integrator (`klanten/routes.mjs:338-339`). Eén niveau: een integrator loopt zelf niet via een ander (`migraties/027-klant-via.sql:1-5`, `server.mjs:854-861`).
- **Gegevens:** leest `klant.via_klant_id` (`migraties/027-klant-via.sql:4`), `project.via_klant_id` (`migraties/1282-integrator-per-project.sql:7`).
- **Toets:** `klanten/toets.mjs:318` (Loopt via), `klanten/toets.mjs:328` (integratorkaart).
- **Zekerheid:** `[gecontroleerd]`. De klantkaart van het team telt een eindklant via een project niet mee; zie [knelpunten](../../knelpunten.md).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `EIND_IDS`, `MET_EIND` | `klanten/routes.mjs:285`, `klanten/routes.mjs:286` |
| `eindSectie` | `app.js:9096` |
