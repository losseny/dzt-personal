# PDO-23 Eigen groepen van apparaten

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** apparaten onder een eigen groepsnaam als tegel zetten (bijvoorbeeld deurcontrollers of lezers); de soort blijft voor het rapport en de monitoring.
- **Stand in v1:** achter de vlag `projectdoc.punten` (begint uit): het veld Groep en de knop + Groep staan alleen op het scherm met tegels (`werk/scherm.js:2441`, `werk/scherm.js:3149-3150`, `migraties/1420-projectdoc-punten.sql:37-39`). De server neemt `groep` altijd aan via `keurRij` (`werk/projectdoc.mjs:20`). `[gecontroleerd]`.
- **Wie:** zoals PDO-11 en PDO-12.
- **Schermen:** Werk `#doc/<project>`: + Groep (`groepBlad`, `werk/scherm.js:2488-2497`), de tegel `#doc/<project>/groep/<naam>` (`werk/scherm.js:2428-2431`), het veld "Groep (eigen tegel)" in `docBlad` (`werk/scherm.js:3149`, `werk/scherm.js:3159`).
- **Routes, functie of taak:** geen eigen route; het veld `groep` in `POST /api/projectdoc/:id` en `PUT /api/projectdocrij/:id`.
- **Regels:** naam hooguit 60 tekens (`werk/projectdoc.mjs:20`, `migraties/1420-projectdoc-punten.sql:24`). Een groep bestaat pas als er een regel in staat; tot dan onthoudt het toestel de soort in het geheugen (`werk/scherm.js:2485-2487`, `werk/scherm.js:2494`). Een regel met een groep staat alleen onder die groep, niet onder zijn soort (`werk/scherm.js:2400`, `werk/scherm.js:2403`). Het rapport maakt per groep een eigen tabel (`werk/projectdoc-rapport.mjs:107-109`).
- **Gegevens:** `projectdoc.groep`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `groepBlad`, `docNieuweGroep`, `tegelsVan` | `werk/scherm.js:2488`, `werk/scherm.js:2487`, `werk/projectdoc-rapport.mjs:108` |
