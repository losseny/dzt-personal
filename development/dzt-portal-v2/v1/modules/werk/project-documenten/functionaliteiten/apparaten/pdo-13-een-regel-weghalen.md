# PDO-13 Een regel weghalen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een apparaat, document of toegangsregel uit de documentatie halen.
- **Stand in v1:** aan (`werk/projectdoc.mjs:382-393`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar: `cc.eigenaar` en het e-mailadres gelijk aan `EIGENAAR` (`werk/projectdoc.mjs:162`, `werk/projectdoc.mjs:384`, `server.mjs:1066`). De melding bij weigeren noemt een naam (`werk/projectdoc.mjs:162`, namen niet overgenomen).
- **Schermen:** Werk, formulier `docBlad`, knop Weghalen, alleen zichtbaar met `cc.eigenaar` (`werk/scherm.js:267`, `werk/scherm.js:3154-3157`).
- **Routes, functie of taak:** `DELETE /api/projectdocrij/:id?row_version=…&foto_tot=…` (`werk/projectdoc.mjs:382`).
- **Regels:** `row_version` in de query verplicht en gelijk (`werk/projectdoc.mjs:385`). Met `foto_tot`: 409 als er intussen een foto met een hoger id bij kwam (`werk/projectdoc.mjs:386-389`). De rij gaat echt weg; foto's, pins, vervangingen, verbindingen en Neryx-waarnemingen gaan mee door `ON DELETE CASCADE` (`migraties/1143-projectdoc-foto.sql:10`, `migraties/1145-projectdoc-tekening.sql:19`, `migraties/1220-projectdoc-plekken.sql:8`, `migraties/1465-toegang-verbinding.sql:7`, `migraties/1425-neryx-documentatie.sql:28`); een kabel blijft staan zonder verwijzing (`migraties/1228-projectdoc-kabel.sql:28-31`). Er komt geen rij in `projectdoc_versie`; audit `projectdoc.weg` (`werk/projectdoc.mjs:390-391`).
- **Gegevens:** schrijft `projectdoc` en via cascade de genoemde tabellen.
- **Toets:** `werk/toets-projectdoc.mjs:97`, `werk/toets-projectdoc.mjs:516`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/projectdocrij/:id'`, `alleenEigenaar` | `werk/projectdoc.mjs:382`, `werk/projectdoc.mjs:162` |
