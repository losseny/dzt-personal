# Samenwerking: toetsen

**Module:** [Samenwerking](samenwerking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `codex/toets.mjs` (13 regels) | ja, `package.json:18` | Zonder database. `alleenFrontend`: vier toegestane paden (regel 5), negen paden die nooit mogen, waaronder `server.mjs`, een migratie, `dzt-app.css`, `scripts/codex.mjs`, een pad met `..` en `AGENTS.md` (regels 6-7), een lege lijst en een gemengde lijst (regel 8). `inVenster`: elf tijdstippen rond de drie vensters en één in de zomertijd (regels 9-12) |
| `releases/toets.mjs` (102 regels) | ja, `package.json:18` | Met een toetsdatabase. Leeg (regels 27-28); schrijven, de versie, de klantnaam als heel woord, slechte invoer (regels 30-44); wie de versie en de notes ziet (regels 46-53); Gezien, nooit terug, onbekend, een extra veld (regels 55-64); de grens van zeven dagen (regels 65-67); de voortgang van een feedbackmelding en de note bij opgelost met `jouw` (regels 69-91); migratie 1199 heen en terug, alleen als 1199 de laatste migratie is (regels 93-98) |
| `toets.mjs` (deel) | ja | `GET /api/codexpublicatie` als eigenaar 200 en als een ander 404; `POST` lokaal 403 (`toets.mjs:253-256`) |
| `urenmcp/toets.mjs` (deel; module uren-mcp) | niet nagezocht | De tool `wat_is_nieuw` (`urenmcp/toets.mjs:615`, `urenmcp/toets.mjs:718`) |

`bouwpoort.json:12` noemt `codex/toets.mjs` met het getal 2; de betekenis hoort bij de module toetsen-en-poorten.

## Wat de toetsen niet dekken, voor zover te zien

- `scripts/codex.mjs`: geen toets gevonden voor de aanvraag, de review, het publiceren, het terugdraaien of de schakelaar.
- `POST /api/codexpublicatie` met een geldige Access-identiteit: de geslaagde goedkeuring, de afwijzing, de 409 bij een andere stand of commit en de auditregel.
- `releases/release.mjs`: het lezen van de opties en de opdracht `lijst`.
- Het venster Wat is er nieuw en de versieknop in `inbox/inbox.js`: geen toets op het scherm gevonden in de bestanden van deze module.
- Het blok Codex wil publiceren in `portaal/portaal.js`: niet nagezocht in `portaal/toets.mjs`.
- Het terugdraaien van migratie 1199 in `releases/toets.mjs:94`: de voorwaarde is dat 1199 het hoogste nummer in `schema_migratie` is; op het meetpunt bestaan er migraties met een hoger nummer (bijvoorbeeld `migraties/1506-codex-publicatie.sql`), dus dit blok wordt overgeslagen.
- De documenten (`AGENTS.md`, `CLAUDE.md`, `docs/`): geen toets die hun inhoud tegen de code legt.
