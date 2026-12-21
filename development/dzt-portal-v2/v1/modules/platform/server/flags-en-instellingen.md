# Server: flags en instellingen

**Module:** [server](server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De server heeft geen eigen feature flag. `server.mjs` leest wel vlaggen van andere modules; die staan hier omdat ze in dit bestand worden getoetst. De beginwaarde komt uit `inventaris/vlaggen.md`.

## Vlaggen die `server.mjs` zelf leest

| Sleutel | Wat `server.mjs` ermee doet | Beginwaarde (migratie) | Vindplaats |
|---|---|---|---|
| `mail.klaar_todo` | Klaar in DZT Mail sluit ook todo's, alleen voor de eigenaar | false (`303-mail-sync.sql`) | `server.mjs:463` |
| `mail.weging` | de kern voor Open mag een model vragen | false (`113-mail-weging.sql`) | `server.mjs:619` |
| `portaal.offline`, `portaal.offline.team`, `portaal.offline.account:<id>` | het veld `portaal_offline` in `GET /api/ik` | false, false (`1194-portaal-offline.sql`); de sleutel per account staat niet in een migratie volgens de inventaris | `server.mjs:664` |
| `sales.eigen_pipeline` | het veld `kansen` in `GET /api/ik` | false (`006-koppelingen-en-flags.sql`) | `server.mjs:666` |
| `home.dagproef.account:<id>` | het veld `homeDagproef` in `GET /api/ik` | niet gevonden in de inventaris `[onbekend]` | `server.mjs:672` |
| `cc.triage` | de hartslag in `GET /api/achtergrond` | false (`505-triage.sql`) | `server.mjs:694` |
| `ketens.postgres` | bij de start: een plaatshouder als sleutel voor de ketens | false (`1217-ketens-postgres.sql`) | `server.mjs:1735-1737` |
| `ketens.beantwoord`, `ketens.wacht`, `ketens.volgende` | de taken `keten-beantwoord` en `keten-vanzelf` | false (`303-mail-sync.sql`, `304-keten-vanzelf.sql`) | `server.mjs:1821`, `server.mjs:1835-1836` |
| `mail.gmail` | de taak `mail-sync` | false (`105-mail-v1.sql`) | `server.mjs:1846` |
| `notitie.dossier` | de taak `notitie-dossier` | true (`1007-klantdossier.sql`) | `server.mjs:2328` |

Gevonden met zoeken op `vlag(db, '` en `vlag(db, \`` in `server.mjs`. Daarnaast leest `server.mjs` vlaggen via een constante uit een module: `FIT_VLAG`, `OPVOLG_VLAG`, `VERBOUWING_VLAG`, `GROEI_VLAG`, `LEREN_VLAG`, `TIPS_VLAG`, `CONTENT_VLAG`, `FINANCIEN_VLAG`, `LEARNING_VLAG`, `SCHRIJVER_VLAG` (`server.mjs:656-677`) en `KLANT_VLAG` (`server.mjs:1367`). De sleutels en beginwaarden staan bij die modules.

## `config.json` (buiten git, `.gitignore:2`)

| Sleutel | Waarvoor | Vindplaats |
|---|---|---|
| `aud` | de Access-app van `PUBLIEK` en `PUBLIEK_OUD`; ook voor de assistent als `CF_ACCESS_AUD` niet is gezet | `server.mjs:1767-1768` |
| `learning_aud`, `support_aud`, `projecten_aud`, `sales_aud`, `portal_aud`, `urenmcp_aud` | de Access-app per adres | `server.mjs:1767` |
| `support_mailbox` | de supportmailbox voor Service | `server.mjs:1765` |
| `voordeur.adres`, `voordeur.van` | de tweede luisteraar | `server.mjs:1796-1802` |

De waarden staan niet in de repo; welke in productie gezet zijn is `[onbekend]`.

## Omgevingsvariabelen

| Naam | Wat | Vindplaats |
|---|---|---|
| `UREN_PG` | verbindingsstring voor de runtime-rol in toetsen; staat hij gezet, dan geen modelaanroepen voor Open en Zeg het, geen lezers van het Kantoor, geen back-up na Uitgeven en een deel van de taken niet | `db.mjs:17`, `server.mjs:619`, `server.mjs:633`, `server.mjs:949`, `server.mjs:1765`, `server.mjs:2262` |
| `UREN_PG_EIGENAAR` | verbindingsstring voor de eigenaar-rol in toetsen | `db.mjs:17` |
| `CF_ACCESS_AUD` | gaat voor `config.aud` bij de assistent | `server.mjs:1768` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Poort | 8096 | `server.mjs:223` |
| Pool van de app | 15 verbindingen in productie; 5 in een toets | `server.mjs:1707`, `db.mjs:19` |
| Wachten op een verbinding | 10.000 ms | `db.mjs:26` |
| Duur van één statement (runtime) | 120.000 ms | `db.mjs:31` |
| Mutaties tegelijk | 3 | `server.mjs:1127` |
| Wachten op een beurt | 60.000 ms | `server.mjs:1129` |
| Body van een verzoek | 65.536 bytes, met uitzonderingen tot 20.000.000 | `server.mjs:1103`, `server.mjs:1621` |
| Periode van een overzicht | hooguit 400 dagen | `server.mjs:560` |
| Pogingen per IP | 20 per 600.000 ms | `server.mjs:1267-1272` |
| Tijd van schrijven uit een wachtrij | hooguit 14 dagen terug | `server.mjs:1123` |
| Health | antwoord binnen 3000 ms | `server.mjs:1306` |
| `keepAliveTimeout`, `headersTimeout` | 95.000 ms, 100.000 ms | `server.mjs:1776` |
| Uitlopen bij afsluiten | 100 keer 100 ms voor mutaties, 5000 ms voor de pool | `server.mjs:1786-1788` |
| Bewaren van een bon | 90 dagen | `achtergrond.mjs:271` |
| Bewaren van de kern voor Open | 30 dagen | `server.mjs:621` |
| Normuren per week | 0 tot 80 | `server.mjs:768` |
| Node | `>=24.19.0 <25` | `package.json:191` |

## Op het toestel

De server bewaart zelf niets op een toestel. Hij zet cookies door die de loginmodules aanleveren (`set-cookie` in `server.mjs:1366`, `server.mjs:1372`, `server.mjs:1410`, `server.mjs:1413`, `server.mjs:1528`) en stuurt elk statisch bestand met een ETag en `no-cache` (`server.mjs:1287-1288`).
