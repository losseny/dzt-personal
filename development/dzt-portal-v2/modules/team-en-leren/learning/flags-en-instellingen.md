# Learning: flags en instellingen

**Module:** [Learning](learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `learning` | Heel Learning: uit = elke route van het leerdeel, de kennisbank en `GET /api/learningceo` geven 404; de herinneringsronde doet niets; `ik.learning` voor de eigenaar | `false` | `migraties/961-learning.sql:188-189`; `learning/routes.mjs:28`, `learning/routes.mjs:90`, `learning/kennis.mjs:357`, `learning/push.mjs:29`, `server.mjs:673`, `server.mjs:1033` |
| `learning.kennis` | De kennisbank (lezen, schrijven, aanpassen, vragen); ook gelezen door Zoeken, Service en Vraag DZT | `true` | `migraties/1008-kennisbank.sql:21-23`; `learning/kennis.mjs:20`, `learning/kennis.mjs:357`, `learning/kennis-aanpassen.mjs:141` |
| `learning.kennis.bijlagen` | Scripts en bestanden bij een artikel | `false` | `migraties/1415-kennis-bijlagen.sql:21-23`; `learning/kennis.mjs:245`, `learning/kennis.mjs:358` |
| `learning.kennis.export` | De export voor offline | `false` | `migraties/1415-kennis-bijlagen.sql:21-23`; `learning/kennis.mjs:249`, `learning/kennis.mjs:430` |
| `learning.push` | De herinnering echt versturen | `false` | `migraties/997-learning-push.sql:16`; `learning/push.mjs:17` |
| `learning.push.schaduw` | Met `learning.push` uit: alleen vastleggen wie een herinnering zou krijgen | `true` | `migraties/997-learning-push.sql:17`; `learning/push.mjs:17` |

Zetten: `npm run learning -- aan|uit` en `-- push aan|schaduw|uit` (`scripts/learning.mjs:25-42`). De bijlagen en de export: geen opdracht in `scripts/learning.mjs` gevonden `[onbekend]` hoe die aan gaan.

Gelezen maar niet van Learning: `portaal.offline` en verwanten bepalen of Learning offline mag (`server.mjs:664`); `WERK_VLAG` en `SCHRIJVER_VLAG` bepalen waar het dagplan de middag leest (`learning/dagplan.mjs:97-100`).

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Lengte leertekst en opdracht (woorden) | 600 tot 2400, 250 tot 1500 | `learning/stof.mjs:17` |
| Pogingen lesstof, vijf vragen, Vraag erover, Aanpassen | 3, 2, 2, 2 | `learning/stof.mjs:222`, `learning/stof.mjs:455`, `learning/stof.mjs:532`, `learning/kennis-aanpassen.mjs:169` |
| Batch: dagen per keer | standaard 5 | `learning/stof.mjs:374` |
| Weekplan: weken vooruit | 2 | `learning/stof.mjs:349` |
| Weekronde | vrijdag vanaf 16:00 | `learning/stof.mjs:551` |
| Herinnering | werkdag 10:30 tot 17:00, één per dag | `learning/push.mjs:18` |
| Herhaling | 3 en 14 dagen na lezen | `leren/motor.mjs:132` |
| Antwoord losse opdracht en vijf vragen | 4000 tekens | `learning/extra.mjs:218` |
| Inlevering: tekst, link, foto | 8000 tekens, 500 tekens, 4 MB | `learning/routes.mjs:498-504` |
| Vraag erover | 2 tot 1000 tekens, 600 woorden antwoord, 6 eerdere | `learning/stof.mjs:473` |
| Stagetekst | 40000 tekens | `learning/stage.mjs:324` |
| Dagplan: tijd, toevoegen vooruit | 5 tot 600 minuten, 28 dagen | `learning/routes.mjs:646`, `learning/routes.mjs:677` |
| "Vastloopt": niet geopend, niets ingeleverd | 3 en 5 werkdagen | `learning/routes.mjs:157-159` |
| Artikel | titel 300, inhoud 60000 tekens | `learning/kennis.mjs:173` |
| Aanpassen: tekst, PDF, foto's | 20000 tekens, 8 MB, 5 van 5 MB | `learning/kennis-aanpassen.mjs:25-26` |
| Bijlage | 2 MB, elf soorten | `learning/kennis.mjs:246-247` |
| Export: plaatjes | 40 MB | `learning/kennis-export.mjs:9` |
| Plaatje uit Notion | 6 MB | `learning/kennis.mjs:89` |
| Vraag de kennisbank: ids, record | 8 ids, 6000 tekens | `learning/kennis.mjs:411`, `learning/kennis.mjs:314` |
| Verzoek naar de server | `/api/learning` 6 MB, `/api/learningkennisschrijf` 300 kB, `/api/learningkennisbijlage` 2,7 MB, `/api/learningkennisaanpassen` 20 MB | `server.mjs:1621` |
| Startdatum van het dagplan | 27 oktober 2026 | `learning/dagplan.mjs:29` |

## Op het toestel

| Sleutel | Wat | Vindplaats |
|---|---|---|
| `learning-uitleg` (localStorage) | Uitleg gezien | `learning.js:299` |
| `learning-behaald`, `learning-ceo-behaald` (localStorage) | Gevierde mijlpalen | `learning.js:491`, `learning.js:868` |
| `dzt-kennis-export` (localStorage) | Datum van de laatste export | `learning.js:1052` |
| Caches `dzt-learning-1`, `dzt-portaal-aan` | De schil offline | `learning.js:20`, `learning/sw.js:10` |
| Push-abonnement | De herinnering | `learning.js:377-395` |

Meer in [offline en toestellen](offline-en-toestellen.md).
