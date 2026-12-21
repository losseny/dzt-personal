# PDO-07 De documentatiemap maken met de knop

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor een lopend project zonder Drive-map met één klik een kopie van de sjabloonmap in Drive maken; het project krijgt daarna de link naar die map.
- **Stand in v1:** aan; de knop staat los van de schakelaar `project_docmap` (`docmap/docmap.mjs:138-153`). Zonder de Drive-toestemming voor de documentatiemap 409 (`docmap/docmap.mjs:146-147`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken`, niet het agent-account en niet de rollen `stagiair`, `partner` of `klant` (`docmap/docmap.mjs:141`).
- **Schermen:** Werk, projectpagina, vak Documenten: knop "Maak documentatiemap in Drive" als het project geen `drive_map_id` heeft, niet afgerond is en de gebruiker geen partner of stagiair is (`werk/scherm.js:2280-2282`, `werk/scherm.js:4406-4410`). Met een map staat er een link "Documentatiemap in Drive" (`werk/scherm.js:2280`).
- **Routes, functie of taak:** `POST /api/docmap/:id` (`docmap/docmap.mjs:140`), daarin `maakDocmap` (`docmap/docmap.mjs:79-91`) en `kopieerBoom` (`docmap/docmap.mjs:67-73`).
- **Regels:** 409 bij een afgerond project of een project dat al een map heeft (`docmap/docmap.mjs:144-145`). De map komt in de hoofdmap `DZT Klantdocumentatie`, daaronder een map per klant en per project; bestaande mappen met dezelfde naam worden hergebruikt (`docmap/docmap.mjs:20`, `docmap/docmap.mjs:51-56`, `docmap/docmap.mjs:84`). De sjabloonmap wordt recursief gekopieerd; `[Klant]` en `[Systeem]` in namen worden klant- en projectnaam; een spreadsheet wordt overgeslagen; een naam die al bestaat, blijft staan (`docmap/docmap.mjs:27`, `docmap/docmap.mjs:66-73`). Namen hooguit 200 tekens zonder regeleinden (`docmap/docmap.mjs:25`). `project.drive_map_id` wordt alleen gezet als het leeg is (`docmap/docmap.mjs:86`). Een fout van Drive geeft 502 met alleen de statuscode (`docmap/docmap.mjs:148-151`). Per aanvraag aan Drive 60000 ms (`docmap/docmap.mjs:31`). Audit `project.docmap` met `via: 'knop'` (`docmap/docmap.mjs:89`, `docmap/docmap.mjs:148`).
- **Gegevens:** leest `project`, `klant`; schrijft `project.drive_map_id`, `project_docmap`.
- **Toets:** `docmap/toets.mjs:118`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakDocmapRoutes`, `maakDocmap`, `kopieerBoom`, `driveClient`, `vervang` | `docmap/docmap.mjs:138`, `docmap/docmap.mjs:79`, `docmap/docmap.mjs:67`, `docmap/docmap.mjs:37`, `docmap/docmap.mjs:27` |
| knop in het scherm | `werk/scherm.js:2282`, `werk/scherm.js:4406` |
