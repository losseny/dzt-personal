# SCH-43 Een document in huisstijl maken als PDF

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de aanvrager levert de inhoud van een rapport, roadmap, voorstel, technisch document of notitie als blokken. De server keurt de inhoud, maakt de HTML en de PDF, kijkt de PDF na en bewaart het geheel als concept.
- **Stand in v1:** de route zelf heeft geen flag (`huisstijl/routes.mjs:98`); de MCP-tool `document_maken` staat achter `uren.mcp` en `mcp.stijl` (beginwaarde `false`, `migraties/1340-mcp-stijl.sql:37`; `urenmcp/mcp.mjs:1035-1036`). `[gecontroleerd]`.
- **Wie:** de eigen kring: geen agent-account en niet de rol agent, finance, partner, marketing, klant of kantoorscherm (`huisstijl/routes.mjs:69`, `hulp.mjs:13-14`); een ander krijgt 404.
- **Schermen:** geen scherm; alleen de API en de MCP-tool `document_maken` (`urenmcp/mcp.mjs:1486`).
- **Routes, functie of taak:** `POST /api/stijldocumenten` met `document`, `klant_id`, `project_id`, `vervangt` en `via_claude` (`huisstijl/routes.mjs:98-140`).
- **Regels:** de vorm wordt gekeurd met `keurVorm`; een fout geeft 400 met ten hoogste 15 punten (`huisstijl/routes.mjs:101-102`; zie SCH-44). `klant_id` en `project_id` zijn optioneel en moeten een id zijn (`huisstijl/routes.mjs:104-105`); de lezer `klant` eist een klant (`huisstijl/routes.mjs:106`); de klant moet bestaan (404) en het project moet bestaan en bij die klant horen (400) (`huisstijl/routes.mjs:107-108`). De inhoud wordt gekeurd met `keurInhoud` tegen alle klantnamen, de eigen klant en de leveranciers (`huisstijl/routes.mjs:71-77`, `huisstijl/routes.mjs:109-110`). Per persoon ten hoogste 30 documenten per dag in Nederlandse tijd, achter een slot per persoon; daarboven 429 (`huisstijl/routes.mjs:26`, `huisstijl/routes.mjs:121-125`). De HTML komt uit `documentHtml` met de CSS van `care/rapport.css`, het lettertype en het logo (`huisstijl/routes.mjs:28-29`, `huisstijl/routes.mjs:127`; zie SCH-45). De PDF komt uit `maakPdf` van `factuur_pdf.mjs`; begint het resultaat niet met `%PDF-`, dan 500 (`huisstijl/routes.mjs:128-129`). De controle bepaalt `groen` en de punten (`huisstijl/routes.mjs:130-132`; zie SCH-46). Het document wordt altijd bewaard, ook met een rode controle (`huisstijl/routes.mjs:134-137`). Audit `stijl.document` met versie, groen, soort, lezer en `via_claude` (`huisstijl/routes.mjs:138`). Het antwoord geeft id, versie, pagina's, groen, punten en het pad van de PDF (`huisstijl/routes.mjs:139`). De taal is `en` of anders `nl` (`huisstijl/routes.mjs:136`).
- **Gegevens:** schrijft `stijl_document` en `audit_event`; leest `klant`, `project`, `product_prijs`.
- **Toets:** `huisstijl/toets.mjs:127` (een echte PDF) en `huisstijl/toets.mjs:152` (de koppeling, de daglimiet, de audit zonder inhoud).
- **Zekerheid:** `[gecontroleerd]`; `maakPdf` in `factuur_pdf.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/stijldocumenten'` | `huisstijl/routes.mjs:98` |
| `PER_DAG` | `huisstijl/routes.mjs:26` |
| `context` | `huisstijl/routes.mjs:71` |
| `documentMaken` | `urenmcp/mcp.mjs:1035` |
| `maakHuisstijlRoutes` in de server | `server.mjs:930` |
