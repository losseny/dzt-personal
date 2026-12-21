# Kantoor-motor: flags en instellingen

**Module:** [Kantoor-motor](kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Flags (`feature_flag`)

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `kantoor.motor` | De motor (alle antwoorden), Zoek uit, de actiepunten uit notities, de dagzin | false | `migraties/201-kantoor.sql:61`; `kantoor/motor.mjs:1192`, `kantoor/routes.mjs:594`, `kantoor/routes.mjs:292`, `kantoor/routes.mjs:101` |
| `kantoor.meldingen` | De meldronde (nieuwe vraag, nieuw ticket en de rest) | false | `migraties/201-kantoor.sql:62`; `kantoor/motor.mjs:1049` |
| `kantoor.afgehandeld` | Van het bureau gehaald, openhouden, vervallen vanuit de meldronde | false | `migraties/508-kantoor-afgehandeld.sql:6-7`; `kantoor/routes.mjs:70`, `kantoor/bronnen.mjs:352`, `kantoor/motor.mjs:1055` |
| `kantoor.offerte` | De melding van een leveranciersofferte | false | `migraties/507-kantoor-offerte.sql:8`; `kantoor/motor.mjs:1122` |
| `kantoor.push.offerte` | Een push bij die melding (gaat niet: `push: null`) | false | `migraties/507-kantoor-offerte.sql:9`; `kantoor/motor.mjs:1128` |
| `cc.push.opvolging` | Een push uit de dossierronde (gaat niet: `push: null`) | false | `migraties/510-offertedossier.sql:36`; `kantoor/motor.mjs:1153` |
| `cc.opvolgen` | Deals op het bureau van sales | false | `migraties/504-opvolgen.sql:17`; `kantoor/bronnen.mjs:97` |
| `board.tips` | De tipsronde, de routes en de kaart | false | `migraties/616-board-tips.sql:30-31`; `kantoor/tips.mjs:28`, `kantoor/tips.mjs:394`, `kantoor/tips.mjs:415`, `server.mjs:660` |
| `werk.schrijver` | Tickets lezen en schrijven in DZT Service in plaats van Linear | false | `migraties/1091-werk-schrijver.sql:6`; `kantoor/motor.mjs:42`, `kantoor/motor.mjs:790`, `kantoor/bronnen.mjs:35` (module Werk) |

De flags zet de eigenaar met `npm run kantoor -- aan|uit motor|meldingen|tips` (`scripts/kantoor.mjs:1`, `scripts/kantoor.mjs:12`, `scripts/kantoor.mjs:48`); het scherm Instellingen toont ze alleen (`app.js:3185`).

## Instellingen (`instelling`) en omgeving

| Sleutel | Wat | Vindplaats |
|---|---|---|
| `mailteam` | Vaste adressen van de drie mailontvangers voor een taakmail; zetten met `npm run kantoor -- mailteam <naam> <adres>` | `kantoor/motor.mjs:496-506`, `scripts/kantoor.mjs:32-46` |
| `leads_uitsluiten` | De eigen uitsluitlijst voor leads | `kantoor/leads.mjs:60`, `kantoor/leads.mjs:66-73` |
| `board_tips` | De dag van de laatste tipsronde, het aantal en de laatste foutcode | `kantoor/tips.mjs:397-402` |
| `vraag_team` | Beleid van Vraag DZT van oktober: uit, schaduw, aan; begon op schaduw, staat sinds 1344 op uit (sinds 21 december 2026 bij de module Assistent en gesprek, ASS-50) | `migraties/1016-vraag.sql:21`, `migraties/1344-vraagdzt.sql:35`, `kantoor/vraag.mjs:109` |
| `UREN_PG` (omgeving) | Gezet: de motor start niet, de lezers worden niet gezet, de tips en Vraag DZT roepen geen model aan (Vraag DZT van oktober hoort sinds 21 december 2026 bij Assistent en gesprek, ASS-50) | `kantoor/motor.mjs:1189`, `server.mjs:633`, `kantoor/tips.mjs:301`, `kantoor/vraag.mjs:105` |
| `CLAUDE_BIN` (omgeving) | Pad naar de CLI, anders `~/.local/bin/claude` of `claude` | `kantoor/motor.mjs:58-62` |
| `DZT_STEMMEN` (omgeving) | Map met het stemmodel en de cache | `kantoor/stem.mjs:14` |
| `kantoor-kennis/<id>.md` (bestand) | De vaste kennis per medewerker, buiten git | `kantoor/motor.mjs:50-56` |
| `metDagzin` (parameter) | De dagzin; standaard false en niet gezet door de server | `kantoor/routes.mjs:50`, `server.mjs:603-605` |

## Vaste grenzen in de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Daglimiet modelaanroepen | 50 | `kantoor/kern.mjs:228` |
| Bericht, antwoord, onderzoek | 1000, 900, 2500 tekens | `kantoor/kern.mjs:227-228` |
| Context, bij Chief | 25, 80 items | `kantoor/kern.mjs:228` |
| Geschiedenis | 8 berichten | `kantoor/kern.mjs:228` |
| Acties per antwoord, opdracht, les, lessen in de prompt, dagen vooruit voor een dealstap | 3, 500, 300, 30, 90 | `kantoor/kern.mjs:620` |
| Opmerking, mail, opmerking bij meekijken | 1000, 3000, 240 tekens | `kantoor/kern.mjs:466` |
| Board-lid, overleg | 600, 400 tekens | `kantoor/kern.mjs:228` |
| Zoek uit per dag, zoekopdrachten per onderzoek, onderzoeksvraag, zoekvraag, bevindingen | 10, 8, 400, 300, 1500 | `kantoor/kern.mjs:227`, `kantoor/zoekvraag.mjs:10`, `kantoor/zoekvraag.mjs:82`, `kantoor/motor.mjs:250` |
| Pogingen per chat, wachten na een fout, kennis, tussenstand | 3, 2 minuten, 4000 tekens, 400 ms | `kantoor/motor.mjs:47` |
| Tijdslimiet chat, onderzoek, actiepunten, Vraag DZT (Vraag DZT van oktober hoort sinds 21 december 2026 bij Assistent en gesprek, ASS-50), tips | 3 min, 6 min, 120 s, 120 s, 4 min | `kantoor/motor.mjs:81`, `kantoor/motor.mjs:150`, `kantoor/routes.mjs:307`, `kantoor/vraag.mjs:106`, `kantoor/tips.mjs:302` |
| Gesprek getoond | 40 berichten | `kantoor/routes.mjs:26` |
| Opener vers | 10 minuten | `kantoor/routes.mjs:338` |
| Laatst genoemde rij, getypt ja of nee | 15 minuten | `kantoor/routes.mjs:175`, `kantoor/routes.mjs:201` |
| Onderzoek hangt na | 30 minuten | `kantoor/routes.mjs:689` |
| Notitie | 20000 tekens | `kantoor/routes.mjs:260` |
| Dagzin | 6 per dag, 30 minuten rust, 06:00 tot 21:00 | `kantoor/routes.mjs:28`, `kantoor/routes.mjs:107` |
| Mailvragen onthouden, tickets onthouden | 30 s, 5 minuten | `kantoor/bronnen.mjs:61`, `kantoor/bronnen.mjs:28` |
| Agenda voor Chief | vóór 18:00, hooguit 20 | `kantoor/bronnen.mjs:171`, `kantoor/bronnen.mjs:201` |
| Stille klant | 60 dagen, hooguit 5 | `kantoor/bronnen.mjs:91`, `kantoor/bronnen.mjs:113` |
| Leads per import, notitie, bericht | 15, 200, 600 tekens | `kantoor/leads.mjs:10` |
| Van het bureau gehaald | 12 regels, 14 dagen | `kantoor/kern.mjs:880`, `kantoor/bronnen.mjs:458` |
| Tips | ma, wo, vr; 07:00 tot 12:00; 3 per ronde; 14 dagen zichtbaar | `kantoor/tips.mjs:29-31`, `kantoor/tips.mjs:416` |
| Bericht via `npm run kantoor:bericht` (KTM-49) | 1 tot 6000 tekens, na bijknippen | `scripts/kantoor-bericht.mjs:11-12`, `migraties/201-kantoor.sql:14` |
| Vraag DZT van oktober (sinds 21 december 2026 bij de module Assistent en gesprek, ASS-50) | 20 per dag, 4 tot 1000 tekens, context 60000 tekens | `kantoor/vraag.mjs:30-31`, `kantoor/vraag.mjs:163` |
| Stemdeel | 220 tekens | `kantoor/stem.mjs:37` |

## Op het toestel

Zie [offline en toestellen](offline-en-toestellen.md): de weergave in `localStorage` en de kopie van `GET /api/kantoor`.
