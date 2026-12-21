# PRJ-23 Een stap afvinken via de afvinkroute

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een stap afvinken (status klaar, met datum en wie) of terugzetten naar te doen, los van het taakvenster.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projecten.mjs:790`). Het scherm gebruikt deze route niet: het vinkje gaat via `PUT /api/projectstappen/:id` (`werk/scherm.js:4091`). In de gelezen code roept alleen de toets hem aan (`werk/toets.mjs:603`, `werk/toets.mjs:777`).
- **Wie:** `werk.gebruiken`.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `POST /api/projectstappen/:id/af` (`werk/projecten.mjs:789-803`).
- **Regels:** `af` is een boolean; `row_version` klopt; het project is niet afgerond; al af of niet af geeft 409 (`werk/projecten.mjs:791-796`). Af zet status `klaar`, terug zet `todo`; `bezig_sinds` wordt leeg (`werk/projecten.mjs:797-798`). Na af gaan taken die op deze stap wachtten verder (PRJ-24, `werk/projecten.mjs:799`). Audit `projectstap.af` of `projectstap.terug` (`werk/projecten.mjs:801`).
- **Gegevens:** schrijft `projectstap`, `project.row_version`, `audit_event`.
- **Toets:** `werk/toets.mjs:603-605`, `werk/toets.mjs:777`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectstappen/:id/af'` | `werk/projecten.mjs:789` |
