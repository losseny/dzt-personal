# PDO-02 Een Drive-document koppelen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een link naar een document in Google Drive aan een project hangen, optioneel aan een projecttaak of ticket van dat project. Komt hetzelfde bestand nog eens binnen, dan wordt het bestaande record bijgewerkt.
- **Stand in v1:** aan voor de route (`documenten/routes.mjs:74-101`). In de gelezen code van `werk/scherm.js` is geen formulier gevonden dat deze route aanroept; de route wordt aangeroepen door de MCP-tool `document_koppelen` (`urenmcp/mcp.mjs:800-801`, zie PDO-06). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, niet het agent-account (`documenten/routes.mjs:57`).
- **Schermen:** geen scherm gevonden; via Claude.
- **Routes, functie of taak:** `POST /api/projectdocumenten/:id` (`documenten/routes.mjs:74`); keuring in `keurKoppeling` (`documenten/routes.mjs:35-53`).
- **Regels:** titel 1 tot 300 tekens; soort uit `SOORTEN`; status leeg of uit `STATUSSEN`; de url alleen `https://docs.google.com/...` of `https://drive.google.com/...` (`documenten/routes.mjs:20`, `documenten/routes.mjs:37-41`). Zonder `drive_file_id` haalt `driveIdVan` het id uit de link (`/d/<id>`, `/folders/<id>` of `?id=<id>`, `documenten/routes.mjs:29-32`, `documenten/routes.mjs:42`). Versie 1 tot 12 tekens, standaard `1`; bron standaard `hand` (`documenten/routes.mjs:44`, `documenten/routes.mjs:48-51`). Een taak moet een `projectstap` van dit project zijn, een ticket een `werkitem` van dit project of zonder project (`documenten/routes.mjs:77-78`). Een slot per project met `pg_advisory_xact_lock(1191, id)` (`documenten/routes.mjs:79`). Bestaat er al een record met dezelfde `drive_file_id` of dezelfde `bron` plus `extern_id`, dan: 409 als het aan een ander project hangt; anders bijwerken van titel, soort, url, mime, taak en ticket; status en versie alleen als ze zijn meegegeven; een nieuwe versie zet de kopie op `wacht` (`documenten/routes.mjs:80-92`). Een document met soort `offerte` wordt geweigerd (409) als nieuw record en als wijziging naar offerte; de melding verwijst naar Sales (`documenten/routes.mjs:85`, `documenten/routes.mjs:95`). Een nieuw record krijgt kopiestand `wacht` met een Drive-id en `geen_bestand` zonder (`documenten/routes.mjs:96-98`). Audit `document.gekoppeld` of `document.bijgewerkt` met project, `via_claude` en bron (`documenten/routes.mjs:91`, `documenten/routes.mjs:99`).
- **Gegevens:** schrijft `documenten`; leest `project`, `projectstap`, `werkitem`.
- **Toets:** `documenten/toets.mjs:7` (de regels), `documenten/toets.mjs:80` (offerte).
- **Zekerheid:** `[gecontroleerd]`; of er buiten `werk/scherm.js` nog een scherm is dat koppelt, is niet gezocht `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurKoppeling`, `driveIdVan`, `'POST /api/projectdocumenten/:id'` | `documenten/routes.mjs:35`, `documenten/routes.mjs:29`, `documenten/routes.mjs:74` |
