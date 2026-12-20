# MCP-07 De limieten van een persoon lezen

**Module:** [Uren-MCP](../../uren-mcp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een beheerder ziet per collega welke limieten voor Claude gelden, met de standaard en de harde bovengrens erbij.
- **Stand in v1:** aan; geen flag (`urenmcp/limieten.mjs:22-27`).
- **Wie:** `beheer.accounts`, niet het agent-account. Ieder ander krijgt 404 (`urenmcp/limieten.mjs:19`, `urenmcp/limieten.mjs:23`).
- **Schermen:** Command, het venster van een account in Beheer, het blok "Claude (koppeling)" (`claudeLimieten`, `app.js:2907-2922`, getoond in `app.js:2956`).
- **Routes, functie of taak:** `GET /api/mcplimiet/:id` (`urenmcp/limieten.mjs:22-27`), opgenomen in de routes in `server.mjs:934`.
- **Regels:** Een onbekende gebruiker geeft 404 (`urenmcp/limieten.mjs:24`). Het antwoord heeft vier delen: `geldt` (wat nu geldt), `eigen` (de rij van de persoon met `row_version`, of `null`), `standaard` en `hard` (`urenmcp/limieten.mjs:25-26`). Wat geldt is per veld de eigen waarde of de standaard, nooit hoger dan de harde grens (`urenmcp/limieten.mjs:13-16`). Het scherm toont het blok alleen bij een account waarvan de rol niet in een vaste lijst van zes rollen staat (`app.js:2956`).
- **Gegevens:** leest `gebruiker` en `mcp_limiet`.
- **Toets:** `urenmcp/toets.mjs:587-589`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakLimietRoutes`, `'GET /api/mcplimiet/:id'` | `urenmcp/limieten.mjs:18`, `urenmcp/limieten.mjs:22` |
| `limietenVan` | `urenmcp/limieten.mjs:13` |
| `claudeLimieten` | `app.js:2907` |
