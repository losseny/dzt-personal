# SCH-48 De lijst van eigen documenten en de PDF openen

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de maker vraagt de lijst van zijn documenten op en opent de PDF van een document. De eigenaar ziet alle documenten.
- **Stand in v1:** aan; geen flag in de routes (`huisstijl/routes.mjs:142-152`). Er is geen scherm voor de lijst gevonden. `[gecontroleerd]`.
- **Wie:** de eigen kring: geen agent-account en niet de rol agent, finance, partner, marketing, klant of kantoorscherm (`huisstijl/routes.mjs:69`, `hulp.mjs:13-14`); een ander krijgt 404. De lijst: eigen documenten, de eigenaar alles (`huisstijl/routes.mjs:144-146`). De PDF: alleen de maker en de eigenaar; een ander krijgt 404 (`huisstijl/routes.mjs:78-82`). De eigenaar is wie het recht `cc.eigenaar` heeft en het e-mailadres van `EIGENAAR` (`huisstijl/routes.mjs:70`).
- **Schermen:** geen scherm voor de lijst. De PDF opent via de link in het antwoord van de tool `document_maken` (`urenmcp/mcp.mjs:1041`).
- **Routes, functie of taak:** `GET /api/stijldocumenten` (`huisstijl/routes.mjs:142`), `GET /api/stijldocumenten/:id/pdf` (`huisstijl/routes.mjs:148`).
- **Regels:** de lijst geeft id, versie, soort, lezer, titel, pagina's, groen, het moment en de naam van de maker, nieuwste eerst, ten hoogste 200 (`huisstijl/routes.mjs:145-146`). De PDF krijgt als naam de titel in kleine letters met streepjes (ten hoogste 60 tekens) en de versie (`huisstijl/routes.mjs:85`, `huisstijl/routes.mjs:151`). Een ongeldig id geeft 404 (`huisstijl/routes.mjs:80`). Het pad `/api/stijldocumenten` staat in `PORTAAL_PAD`, dus bestaat ook op de host van het portaal (`server.mjs:267`).
- **Gegevens:** leest `stijl_document` en `gebruiker`.
- **Toets:** `huisstijl/toets.mjs:152` (alleen de maker en de eigenaar, het pad op het portaal, op het MCP-adres 404).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/stijldocumenten'` | `huisstijl/routes.mjs:142` |
| `'GET /api/stijldocumenten/:id/pdf'` | `huisstijl/routes.mjs:148` |
| `kanZien`, `vindDoc`, `bestandsnaam` | `huisstijl/routes.mjs:78`, `huisstijl/routes.mjs:79`, `huisstijl/routes.mjs:85` |
