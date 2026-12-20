# SCH-47 Een nieuwe versie van een eigen document

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met `vervangt` wordt een nieuw document de volgende versie in dezelfde reeks als een eerder eigen document. Het oude blijft staan.
- **Stand in v1:** aan als deel van SCH-43; geen eigen flag (`huisstijl/routes.mjs:113`). `[gecontroleerd]`.
- **Wie:** alleen de maker van het eerdere document (`huisstijl/routes.mjs:116`).
- **Schermen:** geen scherm; het veld `vervangt` van de API en van de tool `document_maken`.
- **Routes, functie of taak:** `POST /api/stijldocumenten` met `vervangt` (`huisstijl/routes.mjs:112-120`).
- **Regels:** `vervangt` moet een id zijn (400) en van een eigen document (404) (`huisstijl/routes.mjs:114-116`). Een slot per reeks voorkomt twee gelijke versienummers (`huisstijl/routes.mjs:117`); de versie is de hoogste van de reeks plus één (`huisstijl/routes.mjs:119`). De tabel dwingt `reeks` en `versie` samen uniek af (`migraties/1340-mcp-stijl.sql:26`). De runtime-rol heeft op de tabel alleen `SELECT` en `INSERT`; `UPDATE`, `DELETE` en `TRUNCATE` zijn ingetrokken (`migraties/1340-mcp-stijl.sql:31-32`). De eigenaar kan het document van een ander zien maar niet vervangen (`huisstijl/routes.mjs:78`, `huisstijl/routes.mjs:116`).
- **Gegevens:** schrijft `stijl_document`.
- **Toets:** `huisstijl/toets.mjs:152` (vervangt alleen van jezelf).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het blok `vervangt` | `huisstijl/routes.mjs:112` |
| `UNIQUE (reeks, versie)` | `migraties/1340-mcp-stijl.sql:26` |
