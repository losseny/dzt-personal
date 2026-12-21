# Schil: flags en instellingen

**Module:** [Schil](schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `mcp.stijl` | De groep stijl van de Claude-koppeling: `huisstijl_lezen`, `document_maken`, `mail_opmaken`. De routes in `huisstijl/routes.mjs` kijken zelf niet naar de vlag | `false` | `migraties/1340-mcp-stijl.sql:36-38`; gelezen in `urenmcp/mcp.mjs:70`, `urenmcp/mcp.mjs:131`; gezet met `huisstijl/stijl-cli.mjs:10` |
| `uren.mcp` | De hoofdschakelaar van de Claude-koppeling; zonder deze doet `mcp.stijl` niets | niet in deze module gelezen | `urenmcp/mcp.mjs:129`; genoemd in `huisstijl/stijl-cli.mjs:3`, `huisstijl/stijl-cli.mjs:13` |
| `portaal.offline` | Offline lezen, de schil offline en de wachtrijen over modules heen (SCH-34 tot en met SCH-38), via `portaal_offline` in `/api/ik` | `false` | `migraties/1194-portaal-offline.sql:6`; `server.mjs:664` |
| `portaal.offline.team` | Met `portaal.offline` aan: voor iedereen in plaats van alleen de eigenaar | `false` | `migraties/1194-portaal-offline.sql:7`; `server.mjs:664` |
| `portaal.offline.account:<id>` | Met `portaal.offline` aan: voor dit ene account | geen rij in de migratie; gemaakt door `scripts/uren.mjs:59-60` | `server.mjs:664` |

De schil leest geen vlag rechtstreeks: hij krijgt de uitkomst als velden van `/api/ik` (`portaal_offline`, `command`, `marketing`, `vraagdzt`, `teambord`, `groei`, `fit`, `financien`, `offboarding`, `kansen`) (`dzt-schil.js:717`). Welke vlaggen daarachter zitten hoort bij de modules van die onderdelen.

## Schakelaars zonder vlag

| Schakelaar | Wat | Vindplaats |
|---|---|---|
| De host `portal.dztechnologies.dev` | Het portaalmenu, de knoppen in de kopbalk, Feedback, de check-in en het zoekvenster bestaan alleen hier | `dzt-schil.js:656-658` |
| De hosts `learning.`, `uren.`, `service.` en `projecten.dztechnologies.dev` | De link naar het portaal (SCH-22) | `dzt-schil.js:1303` |
| `data-klant` op `<html>` | Geen lichte stand als standaard en geen inklapbaar menu | `dzt-schil.js:46`, `dzt-schil.js:1397` |
| `body.dzt-venster` | Het venster op de computer en het sectiemenu | `dzt-app.css:156-157`, `dzt-schil.js:1329` |

## Wat de module op het toestel bewaart

| Plek | Sleutel | Wat | Vindplaats |
|---|---|---|---|
| `localStorage` | `dzt-thema` | `licht` of `donker`; afwezig is automatisch | `dzt-schil.js:7`, `dzt-schil.js:871` |
| `localStorage` | `dzt-rustig` | `aan` | `dzt-schil.js:12`, `dzt-schil.js:880` |
| `localStorage` | `dzt-licht` | `aan` of `uit` | `dzt-schil.js:42` |
| `localStorage` | `dzt-portaal` | `1`: het portaalmenu ook op een ander adres (lokaal proberen) | `dzt-schil.js:657` |
| `localStorage` | `dzt-oudadres` | een nagebootste host voor SCH-22 | `dzt-schil.js:1302` |
| `localStorage` | `dzt-menu` | de stand open of dicht per groep, als JSON | `dzt-schil.js:899`, `dzt-schil.js:910` |
| `localStorage` | `dzt-zij` | `in` of `uit` | `dzt-schil.js:1399`, `dzt-schil.js:1410` |
| `localStorage` | `dzt.off.aan`, `dzt.off.wie`, `dzt.off.k:<pad>`, `dzt.off.kennis` | offline: de schakelaar, het account, de kopieën en het moment van de laatste verversing van de kennisartikelen | `dzt-schil.js:235`, `dzt-schil.js:282`, `dzt-schil.js:323`, `dzt-schil.js:405` |
| `sessionStorage` | `dzt-volgende` | de laatst bezochte stapel van Volgende | `dzt-schil.js:1031-1034` |
| `sessionStorage` | `dzt-herlaad` | Command is deze sessie al één keer herladen | `dzt-schil.js:1384-1385` |
| Cache-opslag | `dzt-kennis` | de bewaarde kennisartikelen met plaatjes | `dzt-schil.js:246` |
| Cache-opslag | `dzt-portaal-aan` en de cache van de schil | het merkteken dat offline aan staat; de pagina en haar onderdelen | `schilwerker.js:13`, `schilwerker.js:16` |

## Vaste grenzen en tijden uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Licht thema | van 07:00 tot 19:00, tijdzone Europe/Amsterdam | `dzt-schil.js:8-9` |
| Thema opnieuw bepalen | elke 5 minuten | `dzt-schil.js:17` |
| `dztKleur` | `stil` 10 en 45, `laat` 1 en 15, `trap` 1 en 2, `uren` 0,9 en 0,6 | `dzt-schil.js:26`, `dzt-schil.js:30` |
| Zwak toestel | ten hoogste 4 kernen of ten hoogste 4 GB | `dzt-schil.js:45` |
| Melding onderin | 10000 ms met knop; anders 55 ms per teken, minimaal 3200 en maximaal 7000 ms | `dzt-schil.js:98` |
| Tijdgrens van `api` | 240000 ms schrijven, 8000 ms lezen met kopie, 30000 ms lezen zonder | `dzt-schil.js:435` |
| Offline kopie | 400000 tekens per antwoord, 1500000 in totaal, 14 dagen | `dzt-schil.js:236`, `dzt-schil.js:328` |
| Kennisartikelen verversen | ten hoogste eens per zes uur | `dzt-schil.js:379` |
| Wachtrij van Uren naspelen | elke 30000 ms zolang er iets wacht | `dzt-schil.js:418` |
| Tellers Mail en Chat | elke 60000 ms | `dzt-schil.js:718`, `dzt-schil.js:728` |
| Volgende | elke 120000 ms | `dzt-schil.js:1028` |
| Zoeken | vanaf 2 tekens, 140 ms na de laatste toets, ten hoogste 100 tekens | `dzt-schil.js:1222`, `dzt-schil.js:1226`, `dzt-schil.js:1229` |
| Verversknop | wacht ten hoogste 2500 ms op de werker | `dzt-schil.js:1059` |
| Sectiemenu | minstens 3 secties, ten hoogste 14, naam ten hoogste 60 tekens, pagina hoger dan 1,3 keer het venster | `dzt-schil.js:1337-1339` |
| Ingeklapte zijbalk | 72 px | `dzt-schil.js:1402` |
| Venster op de computer | vanaf 1081 px breed; zijbalk standaard 270 px | `dzt-app.css:157-158` |
| De werker: wachten op het netwerk | 3000 ms; status 502 tot en met 530 telt als geen netwerk | `schilwerker.js:53-54` |
| Documenten per persoon per dag | 30 | `huisstijl/routes.mjs:26` |
| Controle van de PDF | gestopt na 30000 ms | `huisstijl/routes.mjs:49` |
| Document | ten hoogste 60000 tekens; 1 tot 30 secties; 1 tot 60 blokken per sectie; 2 tot 4 cijfers | `huisstijl/document.mjs:22`, `huisstijl/document.mjs:59`, `huisstijl/document.mjs:72-75` |
| Mail | 1 tot 40 blokken; 600 px breed | `huisstijl/mail.mjs:35`, `huisstijl/mail.mjs:57` |
| Controle: rand en kop | 6 mm van de rand; kop vanaf 11,5 pt | `huisstijl/controle.py:21-22` |
| Lijst van documenten | ten hoogste 200 | `huisstijl/routes.mjs:146` |
