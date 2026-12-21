# PDO-38 De kabellijst als xlsx

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de kabellijst downloaden als xlsx in de kolommen van het engineeringpakket plus paneel, poort en slot; met dezelfde knop weer in te lezen.
- **Stand in v1:** aan (`werk/projectdoc.mjs:685-693`). `[gecontroleerd]`.
- **Wie:** het team en de partner van het project (`werk/projectdoc.mjs:687`, `server.mjs:343`).
- **Schermen:** Werk `#doc/<project>/engineering`, knop "Kabellijst (xlsx)" als er kabels zijn (`werk/scherm.js:2749`).
- **Routes, functie of taak:** `GET /api/projectdockabellijst/:id` (`werk/projectdoc.mjs:686`); `kabellijstXlsx` (`werk/engineering.mjs:241`).
- **Regels:** de bestandsnaam komt uit de projectnaam (`werk/projectdoc.mjs:690`); de titel is klant, project en de datum van vandaag in Europe/Amsterdam (`werk/projectdoc.mjs:691-692`). Het blad heet Cable list en begint met de regels "Cable list", de titel, een lege regel en een kopregel met Cable information, Source information en Target information; dan de vijftien kolommen van `KABELLIJST_KOP` en de kabels op kabelnummer, met getallen in hun natuurlijke volgorde (`werk/engineering.mjs:239-246`). `maakXlsx` maakt een zip met deflate, tekst als inline tekst en getallen als getal, zonder opmaak; stuurtekens gaan eruit en een bladnaam is hooguit 31 tekens (`werk/engineering.mjs:247-274`). Het bestand hoort sinds 21 december 2026 bij deze module (eerder PRJ-56 in Projecten).
- **Gegevens:** leest `projectdoc_kabel`, `project`, `klant`.
- **Toets:** `werk/toets-projectdoc.mjs:234`, `werk/toets-projectdoc.mjs:291`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/projectdockabellijst/:id'`, `kabellijstXlsx`, `maakXlsx` | `werk/projectdoc.mjs:686`, `werk/engineering.mjs:241`, `werk/engineering.mjs:249` |
