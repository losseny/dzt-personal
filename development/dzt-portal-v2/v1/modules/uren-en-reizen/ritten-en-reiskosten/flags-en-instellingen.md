# Ritten en reiskosten: flags en instellingen

**Module:** [Ritten en reiskosten](ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Schakelaars en instellingen

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `mail_actie_beleid` `reiskosten.buitenland` | `uit`: de reiskostenautomaat doet niets; `schaduw`: alleen herkennen en reizen vastleggen; `aan`: ook concepten, todo en werkblok | `schaduw` | `migraties/1270-reiskosten-buitenland.sql:56`, `reiskosten.mjs:13`, `reiskosten.mjs:76-77`, `reiskosten.mjs:120` |
| `instelling` `reis_dagtarief` | De dagvergoeding per reisdag in centen; leeg of 0 = geen | 8500, daarna 10000 | `migraties/1270-reiskosten-buitenland.sql:53`, `migraties/1275-reisbudget-verslag-web.sql:7-8`, `reiskosten.mjs:124`, `reiskosten.mjs:256` |
| `instelling` `bedrijf` (`adres`) | Het kantooradres voor `vanaf=kantoor`; zonder adres 409 | niet in deze module gezet | `vertrekadres.mjs:79-80` |
| Het geheim `routes-api` (`uren-routes-api`) | De sleutel van de routedienst; zonder sleutel geen routeberekening (503) | niet in de repo | `vertrekadres.mjs:16`, `vertrekadres.mjs:26-27`, `vertrekadres.mjs:100`, `geheimen.mjs:18`, `sleutel-routes.mjs:22` |
| `project.reisbudget_cent`, `project.reisuur_cent`, `project.reiskosten_opslag_bp` | Per project: budget, reisuurtarief, opslag | leeg; voor één project gezet in een migratie (namen niet overgenomen) | `migraties/1275-reisbudget-verslag-web.sql:10-11`, `migraties/1292-reisuur-tarief.sql:3-4`, `migraties/1292-reisuur-tarief.sql:10-11` |
| `rit_tarief`, `rit_doorbelasting` | De tarieven per km; zonder tarief geen km-vergoeding en geen doorbelasting | geen | `migraties/016-ritten.sql:28-29`, `app.js:1973`, `app.js:2003` |

Er is geen `feature_flag` van deze module in de gelezen code. De module staat per persoon aan of uit via `gebruiker_uit` met de module `ritten` (`hulp.mjs:47`).

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Km per rit | 1 tot en met 20000 hm (0,1 tot 2.000 km) | `ritten.mjs:36`, `migraties/016-ritten.sql:14` |
| Lengte van velden van een rit | `agenda_id` 300, `agenda_titel` 200, `bestemming` 200, `notitie` 500 | `ritten.mjs:39`, `ritten.mjs:41` |
| Bedrag | tot negen cijfers in centen | `ritten.mjs:22` |
| Periode van `GET /api/ritten` | 400 dagen | `ritten.mjs:184` |
| Periode van Ritten nalopen | 100 dagen; het scherm vraagt 91 dagen voor gisteren tot en met gisteren | `ritnalopen.mjs:14`, `ritten/schermen.js:33` |
| Tarief per km | 0 tot en met 500 cent | `ritten.mjs:376`, `ritten.mjs:444` |
| Amex-venster bij koppelen | 3 dagen voor tot 7 dagen na de rit | `ritten.mjs:136` |
| Amex-regels per upload | 20000 | `ritten.mjs:391` |
| Grootte van een upload naar `/api/amexinvoer` | 4.200.000 bytes | `server.mjs:1621` |
| Open Amex-posten in het overzicht | vanaf 10 dagen voor de maand | `ritten.mjs:304`, `ritten.mjs:306` |
| Batches in het exportoverzicht | 24 | `ritten.mjs:324` |
| Bonnen in de ritexport | alleen met een datum voor 17 november 2026 | `ritten.mjs:161` |
| Vertrekadres | 4 tot en met 200 tekens | `vertrekadres.mjs:19`, `migraties/024-vertrekadres.sql:7` |
| Routevragen per gebruiker per dag | 50 | `vertrekadres.mjs:18` |
| Cache van routes | leeg boven 2000 sleutels | `vertrekadres.mjs:102` |
| Wachttijd routedienst | 15 seconden | `vertrekadres.mjs:35` |
| Mail voor reiskosten | laatste 120 dagen | `reiskosten.mjs:86`, `reiskosten.mjs:100` |
| Een reis te oud | meer dan 21 dagen voorbij | `reiskosten.mjs:123` |
| Reizen per ronde | 5 | `reiskosten.mjs:126` |
| Geplande reis | plaats 120, wie 200, notitie 300 tekens | `reiskosten.mjs:322-325` |
| Opslag | 0 tot en met 10000 basispunten | `reiskosten.mjs:308` |
| Wachten op het voorstel na een Amex-upload | 60 keer 500 ms | `ritten.mjs:415` |
| Waarschuwing reisbudget op het scherm | vanaf 80 procent | `werk/scherm.js:3819` |

## Op het toestel

| Wat | Waar | Vindplaats |
|---|---|---|
| "Later" bij de vraag om een vertrekadres in de Uren-app | `localStorage`-sleutel `uren.vertrek.later` via `onthoud` | `urenapp/urenapp.js:93-94`, `urenapp/urenapp.js:638`, `urenapp/urenapp.js:641` |
| Ritten, maandoverzicht en tarieven in de offline kopie van Command; de wachtrij | IndexedDB van Command | `app.js:5282`, `app.js:5286`, `app.js:5096`; zie [offline en toestellen](offline-en-toestellen.md) |
| Niet op het toestel: het km-voorbeeld | | `app.js:5332` |
