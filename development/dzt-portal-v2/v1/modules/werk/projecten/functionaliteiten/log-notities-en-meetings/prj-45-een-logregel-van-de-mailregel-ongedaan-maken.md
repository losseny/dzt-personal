# PRJ-45 Een logregel van de mailregel ongedaan maken

**Module:** [Projecten](../../projecten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een regel die de mailregel of "Werk project bij" in het projectlog zette, weer uit het logboek halen. De regel blijft bestaan met een tijd in `weg`.
- **Stand in v1:** aan achter de vlag `werk` (`werk/projectlog.mjs:21`); of de mailregel regels schrijft, hangt af van het beleid `projectlog` van de module Mail naar werk (`server.mjs:1878-1882`).
- **Wie:** alleen de eigenaar; voor een ander 404 (`werk/projectlog.mjs:67`).
- **Schermen:** Werk, projectpagina, Logboek: bij een regel met bron `mailregel` of `mailvoorstel` de tekst "alleen jij" en een knop Ongedaan (`werk/scherm.js:2331-2333`).
- **Routes, functie of taak:** `POST /api/projectlog/:id/ongedaan` met `regel` (`werk/projectlog.mjs:65-72`), met `projectlogOngedaan` (`mail/projectlog-regel.mjs`).
- **Regels:** welke regels in aanmerking komen en wat er precies verandert, bepaalt `projectlogOngedaan`; die is niet gelezen. Audit `projectlog.ongedaan` (`werk/projectlog.mjs:70`).
- **Gegevens:** schrijft `project_log.weg` (`migraties/1358-mail-projectlog.sql:7`), `audit_event`.
- **Toets:** `mail/toets.mjs` (module Mail naar werk) `[onbekend]`: niet nagelopen welk blok.
- **Zekerheid:** `[gecontroleerd]` voor de route; `[onbekend]` voor `projectlogOngedaan`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/projectlog/:id/ongedaan'`, `projectlogOngedaan` | `werk/projectlog.mjs:65`, `mail/projectlog-regel.mjs` |
