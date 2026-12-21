# Identiteit: flags en instellingen

**Module:** [Identiteit](identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De module heeft geen eigen sleutel in `feature_flag`. `GET /api/ik` leest wel vlaggen van andere modules (`server.mjs:655-680`).

## Standen en instellingen

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `eigenaar_slot.stand` | `uit`: geen tweede slot. `schaduw`: niets geweigerd, de server telt. `aan`: zonder ontgrendeling het beperkte account | `schaduw` | `migraties/1530-eigenaar-slot.sql:10`; `eigenaarslot/slot.mjs:110-116`; gezet met `scripts/eigenaar-slot.mjs` |
| `gebruiker.actief` | Uit: het account komt niet meer binnen. Bij het agent-account de schakelaar van de koppeling | `true`; het agent-account `false` | `migraties/001-basis.sql:10`; `migraties/951-scherm.sql:21`; `server.mjs:494`, `server.mjs:518` |
| `gebruiker_uit` | Per persoon een module uit | geen rijen | `migraties/018-toegang-per-persoon.sql:4` |
| `config.aud`, `learning_aud`, `support_aud`, `projecten_aud`, `sales_aud`, `portal_aud`, `urenmcp_aud` | De `aud` van de Access-app per adres; zonder waarde geeft dat adres 503 | buiten de repo | `server.mjs:1767`, `server.mjs:428-437` |
| Geheim `google-web` | De client van de Google-login; zonder is inloggen met Google niet ingericht | buiten de repo | `server.mjs:1739`, `google-login.mjs:43` |
| Geheim `mcp-agent` | Het geheim van het agent-account; zonder komt het agent-account niet binnen | buiten de repo | `server.mjs:1752`, `server.mjs:418`, `server.mjs:423` |
| De sleutel van de kluis | Versleutelt het geheim van de code-app | buiten de repo | `server.mjs:479`, `eigenaarslot/slot.mjs:46-47` |

De waarden van deze instellingen en geheimen staan niet in de repo en zijn niet overgenomen. De stand in productie is `[onbekend]`.

## Vaste grenzen uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Speling op de tijden in een JWT | 60 seconden | `access.mjs:10` |
| Grootste lengte van een JWT | 8192 tekens | `access.mjs:11` |
| Bewaartijd van de publieke sleutels | `3600e3` ms; bruikbaar tot `86400e3` ms | `access.mjs:77-78` |
| Opnieuw proberen na een mislukte sleutelronde | hooguit elke `60e3` ms | `access.mjs:77` |
| Opnieuw ophalen bij een onbekende `kid` | hooguit elke `300e3` ms | `access.mjs:80` |
| Tijdslimiet bij het ophalen van sleutels | 5000 ms | `access.mjs:67` |
| Geldigheid van het cookie van de inlogstap | `Max-Age=600` | `google-login.mjs:53` |
| Tijdslimiet bij het inwisselen van de code | 20000 ms | `google-login.mjs:63` |
| Sessie: glijdend en uiterste | 30 dagen en 90 dagen | `google-login.mjs:84`, `google-login.mjs:101` |
| Sessie verlengen | hooguit eens per 5 minuten | `google-login.mjs:98` |
| Grootste lengte van het sessiecookie | 100 tekens | `google-login.mjs:95` |
| Bewaarde lengte van de `user-agent` | 200 tekens | `google-login.mjs:85`, `migraties/401-google-login.sql:16` |
| Limiet per IP | 20 pogingen per `600_000` ms | `server.mjs:1267`, `server.mjs:1272` |
| Normuren per week | 0 tot 80, hooguit een decimaal | `server.mjs:768` |
| Ontgrendeling | 12 uur (`SLOT_UUR`) | `eigenaarslot/slot.mjs:29` |
| Bewaartijd van de stand in het geheugen | 5000 ms | `eigenaarslot/slot.mjs:52` |
| Challenge van een passkey | 5 minuten; hooguit 50 tegelijk | `eigenaarslot/slot.mjs:34`, `eigenaarslot/slot.mjs:59` |
| Foute pogingen tot de blokkade | 5 (`MAX_MIS`), dan 15 minuten | `eigenaarslot/slot.mjs:34`, `eigenaarslot/slot.mjs:106` |
| Herstelcodes | 10 codes van 16 tekens | `eigenaarslot/slot.mjs:34`, `eigenaarslot/slot.mjs:37` |
| Passkeys | hooguit 10; naam hooguit 60 tekens | `eigenaarslot/slot.mjs:34`, `eigenaarslot/slot.mjs:167` |
| Body van een aanvraag op het tweede slot | 16384 bytes | `server.mjs:1525` |
| Teller van de schaduw in het log | de eerste keer en daarna elke vijftigste | `server.mjs:1534` |

## Wat de module op het toestel bewaart

Zie [offline en toestellen](offline-en-toestellen.md).
