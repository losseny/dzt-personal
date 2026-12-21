# Regels en ketens: flags en instellingen

**Module:** [Regels en ketens](regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `regels` | De regelronde, de signalen op Open en daarmee de urgent-push van signalen | true | `migraties/1042-regels.sql:22-24`; `regels/routes.mjs:16`, `regels/routes.mjs:60`, `regels/routes.mjs:97` |
| `ketens.beantwoord` | De ronde die een beantwoorde mailstap op Te bevestigen zet | false | `migraties/303-mail-sync.sql:6`; `server.mjs:1821` |
| `mail.klaar_todo` | Klaar in DZT Mail zet de todo's op dat gesprek op Done | false | `migraties/303-mail-sync.sql:5`; `server.mjs:463` |
| `ketens.wacht` | Uit = schaduw; aan = de wachtstap echt op Te bevestigen | false | `migraties/304-keten-vanzelf.sql:5`; `server.mjs:1835` |
| `ketens.volgende` | Uit = schaduw; aan = de eerste open stap echt huidig | false | `migraties/304-keten-vanzelf.sql:6`; `server.mjs:1836` |
| `ketens.postgres` | Ketens lezen en schrijven in `crm_pagina` in plaats van Notion | false | `migraties/1217-ketens-postgres.sql:7-9`; `ketens/ketens-db.mjs:14`, `ketens/ketens-db.mjs:31`, `server.mjs:1735` |

Zetten: `npm run ketens -- aan|uit [beantwoord|klaar_todo|wacht|volgende]` (`scripts/ketens.mjs:17-22`); `ketens.postgres` met `node ketens/ketens-db.mjs --overstap` (`ketens/ketens-db.mjs:84`). Voor `regels` is geen eigen script gevonden.

Een regel heeft daarnaast zijn eigen stand `aan`, `schaduw` of `uit` in `regels/werkstromen.json` (RGL-01); op het meetpunt staan alle tien op `aan` (RGL-15).

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Interval regelronde | `15 * 60e3`; eerste ronde na `45_000` | `server.mjs:2288-2289` |
| Interval keten-rondes | `5 * 60e3` | `server.mjs:1820`, `server.mjs:1833` |
| Geheugen van de ketenlezing | `5 * 60e3` | `ketens/routes.mjs:19` |
| Net geschreven stand voorrang | `60e3` | `ketens/routes.mjs:45` |
| Time-out van een Notion-verzoek | `20000` | `ketens/schrijf.mjs:56` |
| Notion-versie | `2025-09-03` | `ketens/schrijf.mjs:14`, `ketens/mailsync.mjs:20` |
| Hysterese heropenen | 24 uur | `regels/routes.mjs:78-79` |
| Titel en zin van een treffer | 200 en 400 tekens | `regels/routes.mjs:82`, `migraties/1042-regels.sql:9-10` |
| Regel-id, zin | 3-60 tekens a-z, 0-9, -; 10-300 tekens | `regels/kern.mjs:170`, `regels/kern.mjs:172` |
| Veldgrenzen triggers | `rondes` 1-50, `minuten` 0-1440, `dagen` care 7-180, `dagen` inkoop 0-30, `werkdagen` 1-30, lijsten tot 60 tekens per item | `regels/kern.mjs:20`, `regels/kern.mjs:45`, `regels/kern.mjs:67`, `regels/kern.mjs:97`, `regels/kern.mjs:129` |
| Verzamelrij bij meer dan | 5 (orders, inkoop, licenties) | `regels/kern.mjs:140` |
| Licentie vooraf en na | 90 en 30 dagen | `regels/kern.mjs:140` |
| Venster Care-contracten | 180 dagen | `regels/kern.mjs:158` |
| Venster pakbonnen | 60 dagen | `regels/routes.mjs:42` |
| Kleur: deadline nadert, stil | 7 en 7 dagen | `ketens/kern.mjs:29` |
| Stappen per ronde, todo's per Klaar | 5 en 5 | `ketens/mailsync.mjs:21` |
| Plan dit: duur | 480, 240, 120, 60 minuten | `ketens/plan.mjs:11` |
| Plan dit: venster en aantal momenten | 14 dagen, 3 momenten | `ketens/plan.mjs:67` |
| Plan dit: namen in het verzoek | hooguit 5 | `ketens/routes.mjs:70` |
| Pak op: naam keten en stap | 120 en 110 tekens | `ketens/schrijf.mjs:132`, `ketens/schrijf.mjs:135` |
| Nieuwe stap: naam | 3-120 tekens | `ketens/schrijf.mjs:233` |
| Script: schaduw nalezen | 7 dagen | `scripts/ketens.mjs:38` |

## Op het toestel

Niets. De module bewaart niets op het toestel.

## Geheimen

De namen van de plekken: `notion-lezen` en `notion-cc` (`server.mjs:1734`, `server.mjs:1737`). Met `ketens.postgres` aan bij de start en zonder geheim wordt de sleutel de plaatshouder `in-postgres` (`server.mjs:1736-1737`). Waarden niet overgenomen.
