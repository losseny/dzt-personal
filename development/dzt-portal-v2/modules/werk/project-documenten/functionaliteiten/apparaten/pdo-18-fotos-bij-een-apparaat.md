# PDO-18 Foto's bij een apparaat

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** foto's van de plek bij een apparaat maken of uit de galerij kiezen, openen en weghalen.
- **Stand in v1:** aan (`werk/projectdoc.mjs:433-463`). `[gecontroleerd]`.
- **Wie:** toevoegen en openen: `werk.gebruiken` of de partner van het project (`werk/projectdoc.mjs:434`, `werk/projectdoc.mjs:451`, `server.mjs:343`). Weghalen: alleen de eigenaar (`werk/projectdoc.mjs:459`).
- **Schermen:** Werk, apparaatprofiel, blok "Foto's van de plek" met Maak foto (camera aan de achterkant) en Uit galerij (`werk/scherm.js:3133`, `werk/scherm.js:3172-3203`). Het scherm verkleint tot hooguit 1600 px JPEG (`werk/scherm.js:3190`, `werk/scherm.js:3205`).
- **Routes, functie of taak:** `POST /api/projectdocrij/:id/foto` (`werk/projectdoc.mjs:433`), `GET /api/projectdocfoto/:id` (`werk/projectdoc.mjs:449`), `DELETE /api/projectdocfoto/:id` (`werk/projectdoc.mjs:455`).
- **Regels:** JPEG, PNG of WebP, gekeurd op de eerste bytes (`werk/projectdoc.mjs:21`, `werk/projectdoc.mjs:437-440`); hooguit 4.000.000 bytes (413) (`werk/projectdoc.mjs:439`); onderschrift hooguit 200 tekens (`werk/projectdoc.mjs:441-442`); hooguit `MAX_FOTOS` (12) per apparaat (`werk/projectdoc.mjs:22`, `werk/projectdoc.mjs:443`). Een foto verhoogt de `row_version` van de regel niet (`werk/projectdoc.mjs:178`, `werk/projectdoc.mjs:386-387`). Het verzoek mag hooguit 7.100.000 bytes zijn (`server.mjs:1621`). Openen met cache `private, max-age=86400` (`werk/projectdoc.mjs:453`). Audit `projectdoc.foto` en `projectdoc.fotoweg` (`werk/projectdoc.mjs:446`, `werk/projectdoc.mjs:461`). Een foto kan zonder verbinding wachten (`werk/offline.js:30`).
- **Gegevens:** schrijft en leest `projectdoc_foto`; leest `projectdoc`.
- **Toets:** `werk/toets-projectdoc.mjs:105`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `FOTO`, `MAX_FOTOS`, de drie routes, `docFotos`, `verkleinFoto` | `werk/projectdoc.mjs:21`, `werk/projectdoc.mjs:22`, `werk/projectdoc.mjs:433`, `werk/scherm.js:3172`, `werk/scherm.js:3205` |
