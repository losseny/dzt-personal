# PDO-34 Een kabel toevoegen of wijzigen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een kabel met nummer, type, lengte, opmerking, twee einden (een apparaat uit de documentatie of een vrij punt) en optioneel patchpaneel, poort en slot toevoegen of wijzigen.
- **Stand in v1:** aan (`werk/projectdoc.mjs:631-641`, `werk/projectdoc.mjs:658-670`). `[gecontroleerd]`.
- **Wie:** alleen `werk.gebruiken`; een partner leest alleen (403) (`werk/projectdoc.mjs:155`, `werk/projectdoc.mjs:633`, `werk/projectdoc.mjs:661`).
- **Schermen:** Werk `#doc/<project>/engineering`, het formulier `kabelBlad` (`werk/scherm.js:2793`); + Kabel in het paneel Bekabeling zet het apparaat bij Naar (`engVanApparaat`, `werk/scherm.js:2865-2871`, `werk/scherm.js:3119`).
- **Routes, functie of taak:** `POST /api/projectdockabels/:id` (id = project) (`werk/projectdoc.mjs:632`), `PUT /api/projectdockabel/:id` (id = kabel) (`werk/projectdoc.mjs:659`); keuring `keurKabel` (`werk/engineering.mjs:194-237`).
- **Regels:** hooguit `MAX_KABELS` (3000) per project (`werk/engineering.mjs:17`, `werk/projectdoc.mjs:636`). Zonder kabelnummer het volgende vrije; met een paneel zonder poort de eerste vrije poort (`werk/projectdoc.mjs:631`, `werk/engineering.mjs:216`, `werk/engineering.mjs:227`). Een kabelnummer is uniek per project (409) (`werk/engineering.mjs:218`). Van en Naar mogen niet hetzelfde punt zijn (`werk/engineering.mjs:215`). Een patchpoort hoort bij een kabel aan een rack; poort 1 tot 96, slot 1 tot 60; een bezette poort geeft 409 (`werk/engineering.mjs:225-234`). Wijzigen met `row_version` (409) (`werk/projectdoc.mjs:665`). Audit `projectdoc.kabel` met de oude en nieuwe stand (`werk/projectdoc.mjs:639`, `werk/projectdoc.mjs:668`). Nieuw met bron `hand` (`werk/projectdoc.mjs:638`).
- **Gegevens:** schrijft `projectdoc_kabel`; leest `projectdoc`, `projectdoc_engineering`.
- **Toets:** `werk/toets-projectdoc.mjs:227`, `werk/toets-projectdoc.mjs:247`, `werk/toets-projectdoc.mjs:265`, `werk/toets-projectdoc.mjs:268`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `KAB_INS`, `KAB_UPD`, `schrijver`, `keurKabel`, `kabelBlad` | `werk/projectdoc.mjs:156`, `werk/projectdoc.mjs:157`, `werk/projectdoc.mjs:155`, `werk/engineering.mjs:194`, `werk/scherm.js:2793` |
