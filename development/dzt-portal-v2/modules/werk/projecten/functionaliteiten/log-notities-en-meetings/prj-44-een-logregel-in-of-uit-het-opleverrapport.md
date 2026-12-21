# PRJ-44 Een logregel in of uit het opleverrapport

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per regel van het projectlog een vinkje "In het opleverrapport". Alleen wat aangevinkt is, staat in het rapport voor de klant.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projectlog.mjs:21`).
- **Wie:** `werk.gebruiken`.
- **Schermen:** Werk, projectpagina, Logboek en extra werk: een vinkje per regel, niet bij soort mail en niet bij regels van de mailregel (`werk/scherm.js:2316-2320`, `werk/scherm.js:2331-2334`). Een hint zegt bij meerwerk en gebeurtenis dat de klant het leest (`werk/scherm.js:2314`).
- **Routes, functie of taak:** `PUT /api/projectlog/:id/rapport` met `regel` en `in_rapport` (`werk/projectlog.mjs:74-81`).
- **Regels:** de regel moet bij dit project horen, anders 404 (`werk/projectlog.mjs:77-78`). Alleen het vinkje wijzigt; de app heeft in de database alleen UPDATE op die kolom (`migraties/1241-projectlog-rapport.sql:8-11`). Audit `projectlog.rapport` (`werk/projectlog.mjs:79`).
- **Gegevens:** schrijft `project_log.in_rapport`, `audit_event`.
- **Toets:** `oplevering/toets.mjs:164-167`.
- **Zekerheid:** `[gecontroleerd]`; hoe het opleverrapport de regels leest, hoort bij Project-uitvoering.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/projectlog/:id/rapport'` | `werk/projectlog.mjs:74` |
| `vink` in `logKaart` | `werk/scherm.js:2316` |
