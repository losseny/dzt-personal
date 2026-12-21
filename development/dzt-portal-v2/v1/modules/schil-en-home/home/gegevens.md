# Home: gegevens

**Module:** [Home](home.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De module heeft één tabel die alleen zij gebruikt: `dashboard_keuze`, sinds `kantoor/dashboardkeuze.mjs` op 21 december 2026 bij deze module hoort. `GET /api/sectie` en `GET /api/volgende` lezen alleen; de routes van Kies je dashboard lezen en schrijven `dashboard_keuze`; de andere schermen lezen en schrijven via routes van andere modules.

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `werkitem` | Tickets en ander werk. De sectie Werk telt per week de tickets die zijn gemaakt en de dichte tickets die zijn gewijzigd | `1020-werk.sql` | Gelezen door `sectie/sectie.mjs:71-76` (de module Werk is eigenaar) |
| `feature_flag` | De sleutels `portaal.offline`, `portaal.offline.team`, `portaal.offline.account:<id>`, `home.dagproef.account:<id>` en `sales.eigen_pipeline` | `006-koppelingen-en-flags.sql`; rijen in `migraties/1194-portaal-offline.sql:5-7` en `migraties/006-koppelingen-en-flags.sql:9` | Gelezen door `server.mjs:664`, `server.mjs:666`, `server.mjs:672`; geschreven door `scripts/uren.mjs:46-50` |
| `gebruiker` | Het account van de eigenaar wordt opgezocht voor de persoonlijke Home | `[onbekend]` (niet nagekeken) | Gelezen door `scripts/uren.mjs:45` |
| `dashboard_keuze` | Per gebruiker en rol (`it`, `dev`) de gekozen borden (1 tot 15) en een opmerking van hooguit 500 tekens, met de tijd in `op`; sleutel gebruiker en rol | `migraties/1326-dashboardkeuze.sql:5-12` | Gelezen en geschreven door `kantoor/dashboardkeuze.mjs:42-62` (`GET` en `POST /api/dashboardkeuze`), aangeroepen door `kies/scherm.js:122` en `kies/scherm.js:136`. Rijbeveiliging: lezen de eigen rijen of de eigenaar; schrijven, bijwerken en wissen alleen de eigen rijen (`migraties/1326-dashboardkeuze.sql:13-17`); de context zet `inLearning` (`learning/stof.mjs:334-340`) |

Alle andere gegevens op de schermen komen uit routes van andere modules; de lijst staat in [koppelingen](koppelingen.md). Welke tabellen die routes raken staat bij die modules.

## Eenheden en vaste afspraken

- **Minuten.** Uren komen als minuten binnen (`duur_min`, `totaal_min`, `norm_min`) en worden als `u:mm` getoond (`portaal/portaal.js:6`, `sectie/sectie.mjs:20`). De reeks Uren per week in de sectie Werk is in uren met één decimaal (`sectie/sectie.mjs:79`).
- **Centen.** Bedragen komen als centen binnen en worden door honderd gedeeld voor het scherm (`portaal/portaal.js:183`, `portaal/portaal.js:2554`, `sectie/sectie.mjs:145`). De grafiek Gefactureerd en betaald is in hele euro's (`sectie/sectie.mjs:145`).
- **Datums.** Een dag is `JJJJ-MM-DD` in de tijdzone Europe/Amsterdam (`portaal/portaal.js:8`, `sectie/sectie.mjs:21`, `sectie/sectie.mjs:48`). Een week begint op maandag (`portaal/portaal.js:9`, `sectie/sectie.mjs:17`).
- **Reeksen.** Een reeks op een tegel is acht weken, oudste eerst, de laatste is de lopende week (`sectie/sectie.mjs:15`, `sectie/sectie.mjs:24`). Een grafiek per maand gaat over acht maanden (`sectie/sectie.mjs:32`).
- **Een tegel.** `{ href, getal, sub, toon, reeks }`; `getal` is `null` als de bron niet mag of faalde; `toon` is `null`, `let` of `rood` (`sectie/sectie.mjs:37`).
- **Een stapel.** `{ href, titel, n }` (`volgende/volgende.mjs:18-21`).
