# Werknemers en locatie: flags en instellingen

**Module:** [Werknemers en locatie](werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Schakelaars

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `werknemers` (`feature_flag`) | Het ontvangen van seinen van de hook; uit = het sein valt door als een route die niet bestaat. De code leest hem in SQL (`sleutel = 'werknemers'`), niet via `vlag()`; de inventaris ([inventaris/vlaggen.md](../../../inventaris/vlaggen.md), regel 148) noemt hem daarom "niet gevonden in code" | true | `migraties/1293-werknemers.sql:39`, `werknemers/routes.mjs:24` |
| `werknemers.belletje` (`feature_flag`) | Het belletje bij 10 minuten Wacht op jou | false | `migraties/1293-werknemers.sql:40`, `werknemers/routes.mjs:112` |
| `aanwezig` (`locatie_beleid`) | `uit`: geen seintje, geen chip, geen stand; `schaduw`: stand en chip met "(proef)", geen rust; `aan`: ook rust en de avondstand | `uit` | `migraties/701-locatie-aanwezig.sql:5`, `locatie/routes.mjs:21-24`, `locatie/routes.mjs:39`, `locatie/routes.mjs:68` |
| `kantoor.herinnering` (`locatie_beleid`) | De push bij aankomst op kantoor (alleen `aan` of `uit` via het script) | `aan` | `migraties/1475-kantoor-herinnering.sql:5`, `locatie/herinnering.mjs:36`, `scripts/locatie.mjs:20` |
| `todo.postgres` (`feature_flag`, van een andere module) | Zonder deze flag geen herinnering bij aankomst | false | `migraties/1210-todo.sql:19`, `locatie/herinnering.mjs:37` |

Zetten: `npm run werknemers -- aan|uit sein|belletje` en `npm run locatie -- aan|schaduw|uit aanwezig` of `aan|uit kantoor.herinnering` (`scripts/werknemers.mjs:6`, `scripts/locatie.mjs:4-5`).

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Stil na | 30 minuten `bezig` zonder sein | `werknemers/kern.mjs:10` |
| Te groot na | meer dan 3 compacties | `werknemers/kern.mjs:11` |
| Belletje na | 10 minuten op `wacht` | `werknemers/kern.mjs:12` |
| Bewaren van sessies | 30 dagen | `werknemers/kern.mjs:13` |
| Rem op het sein | 600 per werkplek per uur | `werknemers/kern.mjs:14` |
| Lichaam van het sein | 16384 bytes | `server.mjs:1443` |
| Sessie-id | 8 tot 64 tekens | `werknemers/kern.mjs:47`, `migraties/1293-werknemers.sql:14` |
| Titel, computer, map, branch | 120, 40, 80, 80 tekens | `werknemers/kern.mjs:49-50`, `migraties/1293-werknemers.sql:16-19` |
| Taaklijst | 30 stappen, 200 tekens per stap, stapnummer 1 tot 50 | `werknemers/kern.mjs:26-28`, `werknemers/kern.mjs:34` |
| Afsluiting | recap 600, ask 200, 3 knoppen van 40 tekens | `werknemers/kern.mjs:58-60` |
| Bord | sessies van de laatste 24 uur, hooguit 100 | `werknemers/routes.mjs:97` |
| Achtergrondcollega's | log hooguit eens per 60 seconden gelezen | `werknemers/routes.mjs:84` |
| Hook | verzoek 2000 ms, proces 2500 ms, `git` 1500 ms | `werknemers/hook.mjs:93`, `werknemers/hook.mjs:97`, `werknemers/hook.mjs:36` |
| Scherm Werknemers | elke 5 seconden; na fouten tot 60 seconden | `portaal/portaal.js:1833`, `portaal/portaal.js:1850` |
| Weg na | 5 minuten na verbreken | `locatie/kern.mjs:15` |
| Stand vervalt na | 24 uur zonder seintje | `locatie/kern.mjs:16` |
| Rem op het seintje | 30 per toestel per uur | `locatie/kern.mjs:17` |
| Lichaam van het seintje | 1024 bytes | `server.mjs:1429` |
| Werktijd voor de rust | 09:00 tot 17:30, maandag tot en met vrijdag, geen feestdag | `mail/planblok.mjs:33`, `locatie/kern.mjs:43` |
| Stille uren voor werkpushes | vóór 08:00 en vanaf 20:00 | `push.mjs:16`, `push.mjs:101` |
| Herinnering | hooguit 4 titels, regel tot 170 tekens, één per dag | `locatie/herinnering.mjs:30-33`, `locatie/herinnering.mjs:48` |
| Chip opnieuw lezen | hooguit eens per 30 seconden bij terugkeren | `locatie/scherm.js:36` |
| Sleutel in de kop | 43 tekens | `werknemers/routes.mjs:23`, `locatie/routes.mjs:36` |

## Instellingen op de werkplek

| Instelling | Wat | Vindplaats |
|---|---|---|
| `DZT_WERKNEMERS_URL` | Het adres van het portaal voor de hook | `werknemers/hook.mjs:88` |
| `DZT_WERKNEMERS_DEBUG` | Fouten van de hook in de console | `werknemers/hook.mjs:98` |
| `~/.claude/werkplek-sleutel` | De sleutel van de werkplek | `werknemers/hook.mjs:80` |
| `~/.claude/werkplek.json` | `url`, `cf_id`, `cf_secret` voor een andere werkplek via Cloudflare Access (waarden niet overgenomen) | `werknemers/hook.mjs:85-88` |

Op het toestel bewaart het scherm niets: de avondstand is een attribuut op de pagina (`locatie/scherm.js:4`).
