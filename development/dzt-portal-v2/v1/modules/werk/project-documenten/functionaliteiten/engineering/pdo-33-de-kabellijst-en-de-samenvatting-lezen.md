# PDO-33 De kabellijst en de samenvatting lezen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de kabels van een project als tabel met het apparaat aan beide einden, de patchpoorten, de racks en een samenvatting met tellingen en controlepunten; zoeken, filteren op rack, dek en type en sorteren.
- **Stand in v1:** aan (`werk/projectdoc.mjs:596-630`). `[gecontroleerd]`.
- **Wie:** lezen: het team en de partner van het project (`werk/projectdoc.mjs:601`, `werk/projectdoc.mjs:616`, `server.mjs:343`). `mag_wijzigen` alleen met `werk.gebruiken`, `mag_weg` alleen voor de eigenaar (`werk/projectdoc.mjs:609`, `werk/projectdoc.mjs:629`).
- **Schermen:** Werk `#doc/<project>/engineering` (`engineeringPagina`, `werk/scherm.js:2689`); knop Engineering en tegel (`werk/scherm.js:2383`, `werk/scherm.js:2434`); het paneel Bekabeling in het apparaatprofiel (`werk/scherm.js:3112-3120`).
- **Routes, functie of taak:** `GET /api/projectdocengineering/:id` (`werk/projectdoc.mjs:600`), `GET /api/projectdockabels/:id` (`werk/projectdoc.mjs:615`). De rekenregels (`koppel`, `controle`, `racksVan`, `panelenVan`, `volgendNummer`) staan in `werk/engineering.mjs` (`werk/engineering.mjs:283`, `werk/engineering.mjs:299`, `werk/engineering.mjs:424`, `werk/engineering.mjs:154`), dat bij de module Projecten hoort.
- **Regels:** zonder kabels en zonder productenlijst geeft de samenvatting alleen `kabels: 0` (`werk/projectdoc.mjs:605`). De apparaten voor engineering zijn de regels zonder soort document, toegang of spare, nooit een login (`werk/projectdoc.mjs:148-150`). Een rack is een kabeleinde met RACK in het werfnummer of de naam (`werk/engineering.mjs:128`, `werk/scherm.js:2679`).
- **Gegevens:** leest `projectdoc_kabel`, `projectdoc_engineering`, `projectdoc`, `project`, `klant`, `gebruiker`.
- **Toets:** `werk/toets-projectdoc.mjs:173`, `werk/toets-projectdoc.mjs:247`, `werk/toets-projectdoc.mjs:312`.
- **Zekerheid:** `[gecontroleerd]` voor de routes; de rekenregels in `werk/engineering.mjs` zijn niet helemaal gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `docVoorEngineering`, `kabelsVan`, de twee routes, `engineeringPagina` | `werk/projectdoc.mjs:149`, `werk/projectdoc.mjs:152`, `werk/projectdoc.mjs:600`, `werk/scherm.js:2689` |
