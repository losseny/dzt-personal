# PDO-35 Meerdere kabels tegelijk wijzigen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor een aantal gekozen kabels in één keer het type of de lengte zetten.
- **Stand in v1:** aan (`werk/projectdoc.mjs:642-657`). `[gecontroleerd]`.
- **Wie:** `werk.gebruiken` (`werk/projectdoc.mjs:644`).
- **Schermen:** Werk `#doc/<project>/engineering`: kabels aanvinken en type of lengte zetten (`werk/scherm.js:2678`, `werk/scherm.js:2860`).
- **Routes, functie of taak:** `PUT /api/projectdockabels/:id` (id = project) (`werk/projectdoc.mjs:643`).
- **Regels:** 1 tot `MAX_KABELS` ids (`werk/projectdoc.mjs:645`); type hooguit 40 tekens; lengte een getal in meters, met de vlag `geraamd` (`werk/projectdoc.mjs:647-648`); minstens één van beide (`werk/projectdoc.mjs:649`); alle ids moeten in dit project bestaan (404) (`werk/projectdoc.mjs:650-651`). Geen `row_version`. Audit `projectdoc.kabels` op het project met de oude waarden (`werk/projectdoc.mjs:655`).
- **Gegevens:** schrijft `projectdoc_kabel`.
- **Toets:** `werk/toets-projectdoc.mjs:279`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/projectdockabels/:id'` | `werk/projectdoc.mjs:643` |
