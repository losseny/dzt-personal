# Beveiliging: flags en instellingen

**Module:** [Beveiliging](beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Vlaggen

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `beveiliging.bot` | Uit: de ronde doet niets en My DZT krijgt een lege lijst | true | `migraties/1435-securitybot.sql:72`; `beveiliging/bot.mjs:20`, `beveiliging/bot.mjs:26`, `beveiliging/melding.mjs:161` |
| `beveiliging.bot.schaduw` | Aan: alleen vastleggen, alleen de eigenaar ziet de lijst. Uit: tickets, belletjes, dagmail, mailvoorstellen, de lijst voor het team en My DZT | true | `migraties/1435-securitybot.sql:73`; `beveiliging/bot.mjs:20`, `beveiliging/bot.mjs:27`, `beveiliging/melding.mjs:161` |
| `beveiliging.mail` | De dagmail aan de eigenaar | true | `migraties/1445-securitybot-melding.sql:29`; `beveiliging/melding.mjs:23`, `beveiliging/melding.mjs:75` |
| `beveiliging.voorstel` | De mailvoorstellen per klant | true | `migraties/1460-securitybot-voorstel-uit.sql:6`; `beveiliging/melding.mjs:23`, `beveiliging/melding.mjs:127` |
| `beveiliging.teammail` | Aan: de teammail versturen. Uit: alleen een schaduwrij | false | `migraties/1485-securitybot-teammail.sql:22`; `beveiliging/melding.mjs:182`, `beveiliging/melding.mjs:220` |

De stand van de vlaggen in productie is `[onbekend]`. De vlaggen worden gezet met `node beveiliging/bot.mjs` (BEV-18); voor `beveiliging.mail` en `beveiliging.voorstel` heeft dat script geen opdracht (`beveiliging/bot.mjs:330-345`).

## Vaste grenzen uit de code

| Grens | Waarde | Vindplaats |
|---|---|---|
| Tempo KEV, MSRC, CVE | 12, 6 en 4 uur | `beveiliging/bot.mjs:49`, `beveiliging/bot.mjs:56`, `beveiliging/bot.mjs:68` |
| CVE-records per ronde (`CVE_MAX`) | 4000 | `beveiliging/bot.mjs:21` |
| CVE-records tegelijk | 6 | `beveiliging/bot.mjs:73-74` |
| Tijdslimiet ophalen | 120 seconden standaard; 300 seconden voor een MSRC-document en het CVE-log; 30 seconden per CVE-record | `beveiliging/bronnen.mjs:15`, `beveiliging/bot.mjs:60`, `beveiliging/bot.mjs:70`, `beveiliging/bot.mjs:74` |
| Eerste ronde CVE | het laatste etmaal | `beveiliging/bot.mjs:69` |
| Eerste ronde MSRC | 40 dagen terug; altijd alleen documenten van de laatste 60 dagen | `beveiliging/bronnen.mjs:101` |
| Meldingen die gematcht worden | de laatste 60 dagen | `beveiliging/bot.mjs:105` |
| Tickets per ronde (`TICKETS_MAX`) | 20 updates uit hooguit 200 treffers | `beveiliging/bot.mjs:21`, `beveiliging/bot.mjs:164`, `beveiliging/bot.mjs:171` |
| Samenvattingen per ronde (`TEKST_MAX`) | 5; invoer 3000 tekens; uitvoer 700 tekens | `beveiliging/bot.mjs:21`, `beveiliging/bot.mjs:212`, `beveiliging/bot.mjs:214` |
| Model en tijdslimiet van de samenvatting | `sonnet`, 3 minuten | `server.mjs:2199` |
| De lijst | 90 dagen, 400 rijen | `beveiliging/bot.mjs:260-261` |
| Termijn en prioriteit | misbruikt 2 werkdagen en 1; kritiek 5 en 2; de rest 20 en 3 | `beveiliging/match.mjs:177-181` |
| Raming per apparaat | Microsoft 60 en 20 minuten; XProtect 120 en 15; TeamViewer en RustDesk 15; de rest 30 plus 3 | `beveiliging/match.mjs:188-192` |
| Offerte | op afstand minstens 4 uur; op locatie dagen van 480 minuten, minstens 1 | `beveiliging/bot.mjs:279` |
| Versie van software | hooguit 60 tekens | `beveiliging/bot.mjs:312`, `migraties/1435-securitybot.sql:51` |
| Venster dagmail en teammail | werkdagen, geen feestdag, 08:30 tot 18:00 Nederlandse tijd | `beveiliging/melding.mjs:75`, `beveiliging/melding.mjs:184` |
| Mailvoorstellen per ronde (`VOORSTEL_MAX`) | 10; hooguit 8 updates in één mail | `beveiliging/melding.mjs:87`, `beveiliging/melding.mjs:109` |
| Teammail: hoe nieuw een melding moet zijn | 7 dagen | `beveiliging/melding.mjs:223` |
| Apparaten in de tekst Waar | 8 namen en daarna het aantal | `beveiliging/match.mjs:203` |

## Vaste lijsten in de code

- De fabrikanten met hun patronen voor merk, leverancier en firmwarefamilie: `FABRIKANTEN` (`beveiliging/match.mjs:11-31`).
- Systemen die niet als Windows tellen: `GEEN_WINDOWS` en `GEEN_WINDOWS_CLIENT` (`beveiliging/match.mjs:35-36`).
- De Windows-versies en producten van Microsoft die meetellen: `SERVER_VERSIE` en `RELEVANT` (`beveiliging/bronnen.mjs:53-54`).
- De soorten apparaten die meetellen (`beveiliging/bot.mjs:93`).
- Het patroon voor het eigen bedrijf op de klantnaam: `DZT_ZELF` (`beveiliging/bot.mjs:23`).
- De productcodes voor de offerte (`beveiliging/bot.mjs:281-282`).
- De adressen van de drie bronnen (`beveiliging/bronnen.mjs:9-11`) en van Service en My DZT in teksten (`beveiliging/bot.mjs:201`, `beveiliging/melding.mjs:26`, `beveiliging/melding.mjs:89`, `beveiliging/melding.mjs:183`).
- De `User-Agent` bij het ophalen (`beveiliging/bronnen.mjs:16`).

## Op het toestel

De module bewaart niets op het toestel.

## Geheimen

De module leest zelf geen geheim. De verzender `relayMail` van de module Werk leest het geheim `smtp-relay` (`werk/escalatie.mjs:105`; de waarde is niet gelezen).
