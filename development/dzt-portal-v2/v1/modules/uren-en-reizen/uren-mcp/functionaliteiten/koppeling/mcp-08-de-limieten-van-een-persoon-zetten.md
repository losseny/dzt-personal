# MCP-08 De limieten van een persoon zetten

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een beheerder geeft een collega een eigen limiet voor Claude: hoeveel taken, tickets en wijzigingen per dag en hoeveel taken per aanroep. Leeg laten betekent de standaard.
- **Stand in v1:** aan; geen flag (`urenmcp/limieten.mjs:29-51`).
- **Wie:** `beheer.accounts`, niet het agent-account; anders 404 (`urenmcp/limieten.mjs:19`, `urenmcp/limieten.mjs:30`).
- **Schermen:** Command, het venster van een account in Beheer, de knop "Limieten opslaan" (`app.js:2917-2919`). Het scherm heeft vijf velden; `offerte_opstellen` staat er niet bij (`app.js:2909`, `urenmcp/limieten.mjs:8`).
- **Routes, functie of taak:** `PUT /api/mcplimiet/:id` (`urenmcp/limieten.mjs:29-51`).
- **Regels:** Per veld: `null` of een heel getal van 0 tot de harde grens; bij `per_aanroep` vanaf 1. Anders 400 (`urenmcp/limieten.mjs:33-37`). Zonder een veld om te wijzigen: 400 (`urenmcp/limieten.mjs:38`). Bestaat er al een rij, dan moet `row_version` gelijk zijn, anders 409; de rij wordt vastgezet met `FOR UPDATE` (`urenmcp/limieten.mjs:39-41`). De rij bewaart wie het zette en wanneer; `row_version` gaat één omhoog (`urenmcp/limieten.mjs:43-44`). Zonder rij komt er een nieuwe (`urenmcp/limieten.mjs:46-47`). Audit `mcplimiet.gewijzigd` met alleen de namen van de velden (`urenmcp/limieten.mjs:49`). De standaard is `totaal` 3000, `taak_aanmaken` 1000, `taak_bijwerken` 1000, `ticket_maken` 200, `offerte_opstellen` 20 en `per_aanroep` 200; de harde grens is van elk het dubbele (`urenmcp/limieten.mjs:8-9`). Staat er in de tabel iets boven de harde grens, dan geldt toch de harde grens (`urenmcp/limieten.mjs:15`).
- **Gegevens:** leest `gebruiker`; leest en schrijft `mcp_limiet`; schrijft `audit_event`.
- **Toets:** `urenmcp/toets.mjs:590-599`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/mcplimiet/:id'` | `urenmcp/limieten.mjs:29` |
| `STANDAARD`, `HARD`, `VELDEN` | `urenmcp/limieten.mjs:8-10` |
| `claudeLimieten` | `app.js:2907` |
| de tabel | `migraties/1190-mcp-limieten.sql:5-16` |
