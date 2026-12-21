# Werknemers en locatie: gegevens

**Module:** [Werknemers en locatie](werknemers-en-locatie.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Eigen tabellen

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `werknemer_werkplek` | Per werkplek een label (1 tot 40 tekens), de SHA-256 van de sleutel (32 bytes, uniek) en `actief` | `migraties/1293-werknemers.sql:6-10` | geschreven door `scripts/werknemers.mjs`; gelezen door `werknemers/routes.mjs` |
| `ai_sessie` | De huidige stand per Claude-sessie: `sessie_id`, `werkplek_id`, `titel`, `computer`, `map`, `branch`, `stand` (`bezig`, `wacht`, `klaar`, `gestopt`), `taken` (jsonb), `afsluiting` (jsonb), `compacties`, `begonnen`, `laatst`, `wacht_sinds`, `gemeld`, `link` | `migraties/1293-werknemers.sql:13-28`; kolom `link` in `migraties/1295-werknemers-link.sql:3` | `werknemers/routes.mjs`; gelezen door `scripts/werknemers.mjs` |
| `ai_gebeurtenis` | Per sein de soort en de tijd, voor de proef of `update_plan` binnenkomt | `migraties/1293-werknemers.sql:31-36` | `werknemers/routes.mjs` |
| `locatie_beleid` | Schakelaars met de stand `uit`, `schaduw` of `aan`: `aanwezig` (begint `uit`) en `kantoor.herinnering` (begint `aan`) | `migraties/701-locatie-aanwezig.sql:2-5`; rij `kantoor.herinnering` in `migraties/1475-kantoor-herinnering.sql:5` | geschreven door `scripts/locatie.mjs`; gelezen door `locatie/routes.mjs`, `locatie/herinnering.mjs`, `kantoorscherm/routes.mjs` |
| `locatie_toestel` | Per toestel een label (1 tot 40 tekens), de SHA-256 van de sleutel en `actief`; bewust zonder tijdstempels | `migraties/701-locatie-aanwezig.sql:7-12` | geschreven door `scripts/locatie.mjs`; gelezen door `locatie/routes.mjs` |
| `locatie_aanwezig` | Precies één rij: `stand` (`thuis` of `kantoor`), `sinds`, `uit_op`, `gezien_op` en `herinnerd` (de dag van de laatste herinnering) | `migraties/701-locatie-aanwezig.sql:14-21`; kolom `herinnerd` in `migraties/1475-kantoor-herinnering.sql:7` | `locatie/routes.mjs`, `locatie/herinnering.mjs`, `scripts/locatie.mjs`; gelezen door `kantoorscherm/routes.mjs` |

## Tabellen van andere modules

| Tabel | Wat deze module ermee doet | Vindplaats |
|---|---|---|
| `feature_flag` | Leest `werknemers`, `werknemers.belletje` en `todo.postgres`; het script zet de eerste twee | `werknemers/routes.mjs:24`, `werknemers/routes.mjs:112`, `locatie/herinnering.mjs:37`, `scripts/werknemers.mjs:22` |
| `inbox` | Het belletje schrijft een regel met soort `werknemer`; de migratie voegt die soort toe aan de controle | `werknemers/routes.mjs:118-122`, `migraties/1293-werknemers.sql:43-52` |
| `gebruiker` | Het account van de eigenaar voor het belletje en de herinnering | `werknemers/routes.mjs:116`, `werknemers/routes.mjs:121`, `locatie/herinnering.mjs:43-44` |
| `todo` | De herinnering leest open to-do's met `Bij aankomst` = `Kantoor` in `props` | `locatie/herinnering.mjs:41` |
| `push_toestel`, `app_users` | De herinnering leest de toestellen van de eigenaar en zet `verlopen` of `laatst_ok` | `locatie/herinnering.mjs:43-44`, `locatie/herinnering.mjs:59-60` |

## Buiten de database

- Het serverlog `logs/server-<UTC-datum>.log`: de regels `ai-meting` voor de achtergrondcollega's (`werknemers/routes.mjs:63-71`, `werknemers/routes.mjs:89`).
- Op de werkplek: `~/.claude/werkplek-sleutel`, `~/.claude/werkplek.json`, `~/.claude/sessions/*.json` (`werknemers/hook.mjs:21`, `werknemers/hook.mjs:27-28`, `werknemers/hook.mjs:80`, `werknemers/hook.mjs:87`).

## Eenheden en vaste afspraken

- Tijden in `timestamptz`; het bord rekent "vandaag" in `Europe/Amsterdam` (`portaal/portaal.js:1768`), de achtergrondcollega's per UTC-dag (`werknemers/routes.mjs:63`).
- Rust en de werkdag in `Europe/Amsterdam` (`locatie/kern.mjs:21`, `locatie/kern.mjs:43-46`).
- Sleutels: 32 bytes als base64url, 43 tekens; in de database alleen SHA-256 van 32 bytes (`scripts/werknemers.mjs:24`, `scripts/locatie.mjs:31`, `werknemers/routes.mjs:23`, `locatie/routes.mjs:36`, `migraties/1293-werknemers.sql:9`, `migraties/701-locatie-aanwezig.sql:11`).
- `ai_sessie.taken` is een lijst van `{ content, status }`; `afsluiting` is `{ recap, ask?, knoppen? }` (`werknemers/kern.mjs:26`, `werknemers/kern.mjs:60`).

## Rechten op de database

- De runtime-rol `dzt_uren` mag `locatie_beleid` en `locatie_toestel` niet wijzigen (`migraties/701-locatie-aanwezig.sql:23-24`).
- De runtime-rol mag `werknemer_werkplek` alleen lezen en `ai_sessie` en `ai_gebeurtenis` lezen, schrijven en wissen (`migraties/1293-werknemers.sql:54-59`).
- De scripts werken met de rol eigenaar (`scripts/werknemers.mjs:19`, `scripts/locatie.mjs:25`).
