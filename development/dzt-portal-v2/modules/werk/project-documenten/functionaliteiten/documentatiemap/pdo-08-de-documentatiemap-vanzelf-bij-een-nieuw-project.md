# PDO-08 De documentatiemap vanzelf bij een nieuw project

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een achtergrondtaak maakt voor nieuwe projecten zonder Drive-map vanzelf de documentatiemap uit het sjabloon (zoals PDO-07), of legt in de schaduw alleen vast dat hij het zou doen.
- **Stand in v1:** achter de instelling `project_docmap` met de standen `uit`, `schaduw` en `aan`; zonder instelling `uit` (`docmap/docmap.mjs:17`, `docmap/docmap.mjs:93-96`). De taak `docmap` draait elke 10 minuten (`server.mjs:1995-2001`). Welke stand in productie staat: `[onbekend]`.
- **Wie:** geen gebruiker; de taak schrijft namens de eigenaar (het account met het e-mailadres `EIGENAAR`, `server.mjs:1996`). Zonder dat account `geen_eigenaar` (`server.mjs:1997`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** taak `docmap` (`server.mjs:1995`) met `docmapRonde` (`docmap/docmap.mjs:114-135`).
- **Regels:** alleen projecten met een id groter dan `vanaf_id`, zonder `drive_map_id`, niet afgerond, niet uit Harvest (`harvest_id` leeg), niet van een democlant en zonder eerdere uitkomst `gemaakt`, `fout` of `schaduw` in `project_docmap`; hooguit `PER_RONDE` (5) per ronde (`docmap/docmap.mjs:21`, `docmap/docmap.mjs:108-111`). In de schaduw komt per project alleen een rij `schaduw` in `project_docmap` (`docmap/docmap.mjs:119-122`). Zonder Drive-toestemming `niet_gekoppeld` (`docmap/docmap.mjs:123-124`). Een fout wordt één keer geprobeerd en vastgelegd als `drive_<code>`; daarna alleen nog met de knop (`docmap/docmap.mjs:127-131`). In het log alleen ids (`server.mjs:1999`). Audit `project.docmap` met `via: 'ronde'` (`docmap/docmap.mjs:89`, `docmap/docmap.mjs:127`).
- **Gegevens:** leest `instelling`, `project`, `klant`, `project_docmap`; schrijft `project`, `project_docmap`.
- **Toets:** `docmap/toets.mjs:72`, `docmap/toets.mjs:93`, `docmap/toets.mjs:97`, `docmap/toets.mjs:101`, `docmap/toets.mjs:110`, `docmap/toets.mjs:136`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `docmapRonde`, `KANDIDATEN`, `standVanSchakelaar`, taak `docmap` | `docmap/docmap.mjs:114`, `docmap/docmap.mjs:108`, `docmap/docmap.mjs:93`, `server.mjs:1995` |
| `standaardDocmapApi` (token met het geheim `google-drive-docmap`) | `server.mjs:215`, `docmap/docmap.mjs:18` |
