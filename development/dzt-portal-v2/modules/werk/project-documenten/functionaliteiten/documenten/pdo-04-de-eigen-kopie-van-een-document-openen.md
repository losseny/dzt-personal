# PDO-04 De eigen kopie van een document openen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de kopie die het portaal uit Drive heeft opgehaald openen of downloaden, ook als Drive zelf niet bereikbaar is.
- **Stand in v1:** aan (`documenten/routes.mjs:120-131`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, niet het agent-account (`documenten/routes.mjs:121`).
- **Schermen:** Werk, projectpagina, vak Bestanden, link "kopie" als `kopie_stand` `klaar` is (`werk/scherm.js:2277`).
- **Routes, functie of taak:** `GET /api/projectdocument/:id/kopie` (`documenten/routes.mjs:120`).
- **Regels:** zonder kopie 404 "nog geen kopie" (`documenten/routes.mjs:123`). Alleen PDF, PNG, JPEG, GIF en WebP openen in de browser; elk ander type gaat als download met `application/octet-stream` en een `content-disposition: attachment` (`documenten/routes.mjs:22-25`, `documenten/routes.mjs:124-130`). De bestandsnaam komt uit de titel, hooguit 80 tekens, met een extensie uit het type (`documenten/routes.mjs:127-128`). Cache `private, no-store` (`documenten/routes.mjs:129`). De route kijkt niet of de gebruiker het project mag zien buiten `werk.gebruiken`.
- **Gegevens:** leest `document_kopie`, `documenten`.
- **Toets:** `documenten/toets.mjs:65`, `documenten/toets.mjs:80` (HTML nooit inline).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `INLINE`, `EXT`, `'GET /api/projectdocument/:id/kopie'` | `documenten/routes.mjs:22`, `documenten/routes.mjs:23`, `documenten/routes.mjs:120` |
