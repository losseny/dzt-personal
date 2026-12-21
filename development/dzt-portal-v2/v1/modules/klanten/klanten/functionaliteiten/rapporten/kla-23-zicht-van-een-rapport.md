# KLA-23 Zicht van een rapport

**Module:** [Klanten](../../klanten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elk rapport heeft een zicht: openbaar (ook de klant in Mijn DZT), intern (alleen het team) of vertrouwelijk (alleen de eigenaar en de projectleider van het project). De eigenaar zet het zicht op de klantkaart van het portaal.
- **Stand in v1:** aan, zonder flag (`klanten/documenten.mjs:39-45`, `klanten/team.mjs:265-274`). `[gecontroleerd]`.
- **Wie:** zetten: alleen de eigenaar, niet het agent-account (`klanten/team.mjs:64`, `klanten/team.mjs:267`). Lezen: de regel `magZichtSql` in elke leesroute van deze module (`klanten/documenten.mjs:57`, `klanten/documenten.mjs:81`, `klanten/routes.mjs:302`, `klanten/team.mjs:119`, `klanten/team.mjs:246`, `klanten/team.mjs:280`).
- **Schermen:** portaal `/werk#klant/<id>`, een keuzelijst per rapport voor de eigenaar, anders een label (`werk/scherm.js:743`, `zichtKeuze` in `werk/scherm.js:3624-3631`). Een projectleider zet het zicht bij zijn project via een route van de module Projecten (`werk/projecten.mjs:550`).
- **Routes, functie of taak:** `POST /api/werkklant/:id/documentzicht` (`klanten/team.mjs:266`); `magZichtSql` en `ZICHTEN` (`klanten/documenten.mjs:44-45`).
- **Regels:** vertrouwelijk is zichtbaar voor wie eigenaar is of `leider_id` van het project van het rapport (`klanten/documenten.mjs:45`); `b.d` een id en `zicht` uit de drie waarden (`klanten/team.mjs:268-269`); alleen een rapport van deze klant of een eindklant (`klanten/team.mjs:25`, `klanten/team.mjs:270`); een nieuw rapport begint intern, behalve wat voor de klant gemaakt is (`migraties/1430-klantstand-en-zicht.sql:9-19`); wat er vóór 13 december 2026 stond, kreeg `openbaar` (`migraties/1430-klantstand-en-zicht.sql:10-11`). Audit `document.zicht` (`klanten/team.mjs:272`).
- **Gegevens:** schrijft `klant_document.zicht` (`migraties/1430-klantstand-en-zicht.sql:11`), `audit_event`.
- **Toets:** `klanten/toets-documenten.mjs:101-118`. Geen toets gevonden die `POST /api/werkklant/:id/documentzicht` aanroept.
- **Zekerheid:** `[gecontroleerd]`. Hoe Mijn DZT het zicht openbaar gebruikt, staat in de module Klantportaal (niet gelezen).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `magZichtSql`, `ZICHTEN` | `klanten/documenten.mjs:45`, `klanten/documenten.mjs:44` |
| `'POST /api/werkklant/:id/documentzicht'` | `klanten/team.mjs:266` |
| `zichtKeuze` | `werk/scherm.js:3624` |
