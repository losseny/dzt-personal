# PDO-03 Status, versie of titel van een document wijzigen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de status (concept, ter review, verzonden, geaccepteerd, vervallen), de versie of de titel van een gekoppeld document aanpassen. Afsluiten is de status `vervallen`; verwijderen bestaat niet.
- **Stand in v1:** aan (`documenten/routes.mjs:103-118`). Aangeroepen door de MCP-tool `document_bijwerken` (`urenmcp/mcp.mjs:811-816`); in `werk/scherm.js` is geen aanroep gevonden. `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, niet het agent-account (`documenten/routes.mjs:104`).
- **Schermen:** geen scherm gevonden; via Claude.
- **Routes, functie of taak:** `PUT /api/projectdocument/:id` (`documenten/routes.mjs:103`).
- **Regels:** `row_version` verplicht en gelijk aan de stand in de database, anders 409 (`documenten/routes.mjs:107`). Alleen status, versie en titel; zonder een van de drie 400 (`documenten/routes.mjs:109-112`). Een nieuwe versie zet de kopie op `wacht` als er een Drive-id is (`documenten/routes.mjs:114`). Audit `document.gewijzigd` met de gewijzigde velden (`documenten/routes.mjs:116`). De route kent geen DELETE en de rol in de database heeft geen DELETE op `documenten` (`migraties/1191-documenten.sql:48`).
- **Gegevens:** schrijft `documenten`.
- **Toets:** `documenten/toets.mjs:58`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/projectdocument/:id'` | `documenten/routes.mjs:103` |
