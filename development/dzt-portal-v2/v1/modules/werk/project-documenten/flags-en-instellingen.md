# Project-documenten: flags en instellingen

**Module:** [Project-documenten](project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Vlaggen en schakelaars

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `werk` | Alle routes van de documentatie en de documenten; zonder 404 | false (`migraties/1020-werk.sql:135`) | `werk/spiegel.mjs:19`, `werk/projectdoc.mjs:165`, `documenten/routes.mjs:57` |
| `projectdoc.punten` | Plekken, het scherm met tegels, eigen groepen, de geschiedenis in het formulier, de plekken in het rapport en in de MCP | false | `migraties/1420-projectdoc-punten.sql:37-39`, `werk/projectdoc.mjs:106` |
| `neryx.doc` | De twee routes van Neryx en de lijst "Gevonden op het netwerk" | false | `migraties/1425-neryx-documentatie.sql:40-43`, `neryx/doc.mjs:16`, `werk/projectdoc.mjs:268` |
| `neryx.doc.schrijven` | Neryx werkt bekende apparaten bij; uit = schaduw | false | `migraties/1425-neryx-documentatie.sql:40-43`, `neryx/doc.mjs:96` |
| instelling `project_docmap` | De documentatiemap vanzelf: `uit`, `schaduw` of `aan`, met `vanaf_id` | zonder rij `uit` | `docmap/docmap.mjs:17`, `docmap/docmap.mjs:93-96` |

## Geheimen (alleen de naam van de plek)

| Geheim | Waarvoor | Vindplaats |
|---|---|---|
| `google-drive-lezen` | Lezen in Drive voor de kopie (`drive.readonly`) | `documenten/routes.mjs:8`, `documenten/routes.mjs:18` |
| `google-drive-docmap` | De documentatiemap maken | `docmap/docmap.mjs:13`, `docmap/docmap.mjs:18`, `server.mjs:215` |
| `mail-sleutel` | De kluis voor wachtwoorden | `werk/projectdoc.mjs:48`, `server.mjs:1066` |

## Vaste waarden in de code

| Waarde | Wat | Vindplaats |
|---|---|---|
| `MAX_KOPIE` 25 MB | Grootste kopie uit Drive | `documenten/routes.mjs:17` |
| 10 per ronde, 5 minuten per ronde, 120000 ms per aanvraag | Kopieerronde | `documenten/routes.mjs:143`, `documenten/routes.mjs:156`, `documenten/routes.mjs:151` |
| `SOORTEN`, `STATUSSEN` van documenten | 8 soorten, 5 statussen | `documenten/routes.mjs:15-16` |
| `SJABLOON`, `HOOFDMAP` | De sjabloonmap in Drive (id) en de naam van de hoofdmap | `docmap/docmap.mjs:19-20` |
| `PER_RONDE` 5, 60000 ms per aanvraag | Documentatiemap | `docmap/docmap.mjs:21`, `docmap/docmap.mjs:31` |
| `SOORTEN`, `STANDEN` van de documentatie | 8 soorten, 5 standen | `werk/projectdoc.mjs:17`, `werk/projectdoc.mjs:19` |
| `VELDEN` | Lengte per veld van een regel | `werk/projectdoc.mjs:20` |
| `MAX_FOTOS` 12, 4.000.000 bytes per foto | Foto's per apparaat | `werk/projectdoc.mjs:22`, `werk/projectdoc.mjs:439` |
| `MAX_TEKENINGEN` 20, `MAX_PINS` 400, 6.000.000 bytes | Tekeningen | `werk/projectdoc.mjs:23`, `werk/projectdoc.mjs:542` |
| `MAX_RAPPORT` 60.000.000 bytes | Foto's in één rapport | `werk/projectdoc.mjs:24` |
| wachtwoord 200 tekens | Grootste wachtwoord | `werk/projectdoc.mjs:186`, `werk/projectdoc-import.mjs:22` |
| `PUNT_STATUSSEN`, `PUNT_VELDEN`, 20 kenmerken | Plekken | `werk/projectdoc.mjs:107-108`, `werk/projectdoc.mjs:126` |
| 4 uur | Een verbinding gaat vanzelf dicht | `werk/projectdoc.mjs:168` |
| 50 verbindingen, 100 geschiedenisregels, 100 meldingen per pagina, 20 tickets | Lengte van lijsten | `werk/projectdoc.mjs:429`, `werk/projectdoc.mjs:184`, `werk/projectdoc.mjs:483`, `werk/projectdoc.mjs:487` |
| `MAX_KABELS` 3000, `MAX_PRODUCTEN` 5000, `MAX_XLSX` 1.500.000 | Engineering | `werk/engineering.mjs:17` |
| `REM_PER_UUR` 60, `MAX_ITEMS` 500, 512 KB | Neryx | `neryx/doc.mjs:17`, `server.mjs:1480` |
| `MODEL_RUIS` | Merknamen en woorden die niet meetellen in de modelsleutel | `werk/projectdoc.mjs:27` |
| `RUSTDESK` | Server en publieke sleutel van RustDesk (waarde niet overgenomen) | `werk/scherm.js:2588` |
| Verzoekgrootte | Foto en modelfoto 7.100.000, tekening 9.000.000, inlezen engineering 4.300.000 bytes | `server.mjs:1621` |

## Wat de module op het toestel bewaart

Met Offline beschikbaar: de antwoorden van `/api/projectdoc/:id` (zonder login, wachtwoord, IP, kabels en toegangsregels) en `/api/projectdoctekeningen/:id` in IndexedDB; de wachtrij voor wijzigingen aan een regel en foto's (`werk/offline.js:22-51`). Het scherm onthoudt in het geheugen de zoekterm, filters, open groepen en de soort van een nieuwe groep (`werk/scherm.js:2341`, `werk/scherm.js:2487`). Zie [offline en toestellen](offline-en-toestellen.md).
