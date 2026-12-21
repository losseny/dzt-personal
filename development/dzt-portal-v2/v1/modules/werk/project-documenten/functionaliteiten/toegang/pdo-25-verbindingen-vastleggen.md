# PDO-25 Verbindingen vastleggen

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij Verbind start een sessie (wie, project, toegangsregel, starttijd); Einde sessie legt het einde vast. Een lijst Verbindingen toont wie wanneer hoe lang verbond.
- **Stand in v1:** aan (`werk/projectdoc.mjs:402-431`); de knoppen staan er alleen bij een RustDesk-regel (`werk/scherm.js:2612-2614`, `werk/scherm.js:2622`). `[gecontroleerd]`.
- **Wie:** starten en stoppen: wie de documentatie mag lezen, stoppen alleen de eigen sessie (`werk/projectdoc.mjs:409`, `werk/projectdoc.mjs:415`, `werk/projectdoc.mjs:418`). Lezen: de eigenaar en de rol `techlead` alles van het project, een ander alleen zijn eigen (`werk/projectdoc.mjs:426`). Deze routes staan niet in de lijst van de partner (`server.mjs:341-343`).
- **Schermen:** Werk, blok Inloggen op afstand: Verbind, Einde sessie (`eindeKnop`, `werk/scherm.js:2629-2639`) en het inklapblok Verbindingen (`werk/scherm.js:2641-2656`).
- **Routes, functie of taak:** `POST /api/projectdocrij/:id/verbind` (`werk/projectdoc.mjs:407`), `POST /api/projectdoc/:id/sessieeinde` (`werk/projectdoc.mjs:414`), `GET /api/projectdoc/:id/verbindingen` (`werk/projectdoc.mjs:423`).
- **Regels:** Verbind alleen op een regel met soort `toegang` (`werk/projectdoc.mjs:410`). Een sessie die na 4 uur nog open staat, krijgt bij het volgende starten, stoppen of lezen het einde start + 4 uur en `niet_gestopt` (`werk/projectdoc.mjs:168`, `werk/projectdoc.mjs:411`, `werk/projectdoc.mjs:417`, `werk/projectdoc.mjs:425`). Einde sessie geeft de duur in minuten; zonder eigen open sessie 404 (`werk/projectdoc.mjs:418-420`). De lijst geeft de laatste 50 (`werk/projectdoc.mjs:427-429`). De duur is wat iemand aanklikt (`werk/projectdoc.mjs:405`, `werk/scherm.js:2651`). In de tabel alleen ids (`migraties/1465-toegang-verbinding.sql:3-4`).
- **Gegevens:** schrijft en leest `toegang_verbinding`; leest `projectdoc`, `gebruiker`.
- **Toets:** `werk/toets-projectdoc.mjs:718`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `sluitVergeten`, de drie routes, `verbindingenBlok` | `werk/projectdoc.mjs:168`, `werk/projectdoc.mjs:407`, `werk/scherm.js:2641` |
