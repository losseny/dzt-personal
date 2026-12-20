# Module: Beveiliging

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept. Geschreven in twee gangen: de eerste is afgebroken, de tweede heeft de code opnieuw gelezen, vindplaatsen nagelopen en de bestanden over verschillen, knelpunten en open vragen toegevoegd.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module Beveiliging is de securitybot. Hij haalt openbare beveiligingsmeldingen op bij Microsoft (MSRC), CVE.org en CISA KEV, legt ze naast de documentatie van de systemen bij klanten (`projectdoc` en `projectdoc_software`) en maakt per melding per klant één treffer met een vervolgstap: wat, waar, wie, wanneer, hoe lang en met of zonder contract. Het scherm staat in Service onder `#beveiliging` (`werk/scherm.js:1400`), met een regel op Home van het portaal voor de eigenaar (`portaal/portaal.js:100-107`). Met de bot in de stand `aan` komen er tickets, belletjes, een dagmail, mailvoorstellen en een teammail bij; in de stand `schaduw` legt de bot alleen vast. De code noemt het "een regel, geen AI", behalve de korte samenvatting van een melding (`beveiliging/bot.mjs:4`).

## Afbakening en bestanden

Erbij: het ophalen uit de drie bronnen, het matchen, de vervolgstap, het ticket per update, de lijst in Service, de offerte zonder contract, het wegzetten, de software per apparaat, de samenvatting, de vier soorten meldingen (belletje, dagmail, mailvoorstel, teammail), de gegevens voor het tabblad Security van My DZT en de schakelaars.

Niet erbij (zie [koppelingen](koppelingen.md)): tickets en de escalatie (Werk), de documentatie per project (`projectdoc`, Werk), Care-contracten (Care), het offerteconcept (Sales), de mailconcepten en de stapel met voorstellen in Command (Mail), de inbox, de huisstijl van de mail, het klantportaal My DZT, de klantkaart met het vinkje technisch contact (Klanten) en het licentieoverzicht.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `beveiliging/bot.mjs` | De rondes (ophalen, matchen, tickets, samenvatting), de vijf routes, de schakelaar op de opdrachtregel | 349 |
| `beveiliging/bronnen.mjs` | De drie bronnen: adressen, ophalen met tijdslimiet, de lezers van CVE, MSRC en KEV | 107 |
| `beveiliging/match.mjs` | Puur: fabrikanten, versies vergelijken, matchen, termijn, raming, vervolgstap | 222 |
| `beveiliging/melding.mjs` | Belletje, dagmail, mailvoorstel per klant, teammail, de gegevens voor My DZT | 247 |
| `beveiliging/toets.mjs` | Moduletoets | 366 |
| `beveiliging/fixtures/` | Acht JSON-bestanden met ingekorte antwoorden van de bronnen voor de toets | niet geteld |
| `migraties/1435-securitybot.sql` | `advisory`, `advisory_treffer`, `projectdoc_software`, `beveiliging_cursor`, de bron `beveiliging` op `werkitem`, twee vlaggen | 80 |
| `migraties/1445-securitybot-melding.sql` | Kolommen `gemeld`, `gemaild`, `mail_voorstel`; `beveiliging_dagmail`; soort `beveiliging` in `inbox` en `mail_drafts`; vlag `beveiliging.mail` | 39 |
| `migraties/1460-securitybot-voorstel-uit.sql` | Vlag `beveiliging.voorstel` | 7 |
| `migraties/1485-securitybot-teammail.sql` | `beveiliging_teammail`, vlag `beveiliging.teammail` | 27 |
| `server.mjs` | Import, de routes inhangen, het pad op de hosts van Werk, de twee achtergrondtaken | 2411 (deel) |
| `werk/scherm.js` | De pagina Beveiliging, het paneel Software, de link in Support deze week, de route `#beveiliging` | 5067 (deel) |
| `portaal/portaal.js` | De regel Beveiliging op Home voor de eigenaar | 2827 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:213` (import), `server.mjs:250` (`beveiliging` en `projectdocsoftware` in `WERK_PAD`), `server.mjs:1065` (`maakBeveiligingRoutes`), `server.mjs:2192-2199` (de taken `beveiliging` en `beveiliging-tekst`); `werk/scherm.js:1397-1453`, `werk/scherm.js:1485`, `werk/scherm.js:3123`, `werk/scherm.js:4995-5006`; `portaal/portaal.js:100-107`; `achtergrond.mjs:47` (de soort van de twee taken). In `app.js`, `dzt-schil.js` en `toets.mjs` staat niets van deze module zelf; `app.js:4609` en `app.js:4624` geven alleen een label aan een mailvoorstel van de soort `beveiliging` (module Mail).

Gelezen, helemaal: `beveiliging/bot.mjs`, `beveiliging/bronnen.mjs`, `beveiliging/match.mjs`, `beveiliging/melding.mjs`, de vier migraties hierboven.

Gelezen, deels: `beveiliging/toets.mjs` (regels 1-40 en de commentaarregels en toelichtingen van de blokken, niet elke bewering); `server.mjs` (213, 250, 316, 1060-1066, 1337-1339, 2186-2200); `werk/scherm.js` (795-803, 1395-1490, 3123, 4995-5006); `portaal/portaal.js` (96-110); `klantportaal/scherm.js` (45-71, 405-420, 752); `klantportaal/routes.mjs` (28, 378-385); `werk/escalatie.mjs` (12-20, 76-81, 101-108, 128-145); `werk/kern.mjs` (17-23); `werk/routes.mjs` (94-106); `klantportaal/smtp.mjs` (60-125); `mail/stapel.mjs` (278-294); `klanten/routes.mjs` (392-402); `voortgang/routes.mjs` (57-58, 108); `licentie/licentie.mjs` (330-340); `migraties/1080-inbox.sql` (25-29); `inbox/inbox.js` (18, 60-66); `licentie/licentie.mjs` (322-330); `migraties/007-rechten-runtime-rol.sql` (11-14); `bouwpoort.mjs` (1-8); `werk/toets-escalatie.mjs` (178-183); `CLAUDE.md` (3698-3790); `docs/handboek/moduleoverzicht.md` (63).

Niet gelezen: de inhoud van `beveiliging/fixtures/` (invoer voor de toets); `huisstijl/mail.mjs`, `mail/concepten.mjs`, `mail/gmail-dienst.mjs`, `mail/planblok.mjs`, de route `POST /api/offerteconcept` en `hulp.mjs` (van andere modules, alleen als koppeling genoemd); het plan `plannen/securitybot-14dec.md` (staat niet in de repo, zie `beveiliging/bronnen.mjs:2`).

Een bestand over offline en toestellen ontbreekt: de module bewaart niets op het toestel en heeft geen wachtrij.

## Wie mag wat

De rij rol per recht komt uit [inventaris/rechten.md](../../../inventaris/rechten.md). Welke rechten een rol in productie heeft, is `[onbekend]`.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar: `cc.eigenaar`, geen agent, het e-mailadres gelijk aan `EIGENAAR` | De hele lijst in elke stand van de bot, ook in de schaduw en ook de rijen zonder contract; een offerte-concept maken; elke treffer wegzetten | `beveiliging/bot.mjs:246`, `beveiliging/bot.mjs:251`, `beveiliging/bot.mjs:257-258`, `beveiliging/bot.mjs:273`, `server.mjs:316`, `server.mjs:1065` |
| Het team: `werk.gebruiken`, geen agent (in de migraties: admin, manager, medewerker, techlead) | Alleen in de stand `aan`: de rijen met contract zien en zo'n rij wegzetten. In elke stand: de software per apparaat lezen en zetten | `beveiliging/bot.mjs:247`, `beveiliging/bot.mjs:251`, `beveiliging/bot.mjs:258`, `beveiliging/bot.mjs:260`, `beveiliging/bot.mjs:303`, `beveiliging/bot.mjs:309` |
| Een agent (`ik.agent`) | Niets: alle vijf routes geven 404 | `beveiliging/bot.mjs:246-247` |
| Een partner in het scherm van Werk | Geen pagina Beveiliging en geen paneel Software in het scherm; de routes zelf kijken alleen naar `werk.gebruiken` | `werk/scherm.js:4995`, `werk/scherm.js:3123`, `beveiliging/bot.mjs:303` |
| Een klant in My DZT | Leest de open updates van de eigen klant, alleen in de stand `aan` | `beveiliging/melding.mjs:160-170`, `klantportaal/routes.mjs:384` |
| De databaserol `eigenaar` op de server | De schakelaars zetten met `node beveiliging/bot.mjs` | `beveiliging/bot.mjs:326-348` |

Wie geen toegang heeft, krijgt 404 met `onbekend`, niet 403 (`beveiliging/bot.mjs:251`, `beveiliging/bot.mjs:258`, `beveiliging/bot.mjs:273`, `beveiliging/bot.mjs:303`).

## Functionaliteiten

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| BEV-01 | Meldingen van Microsoft ophalen (MSRC) | aan, achter `beveiliging.bot` (beginwaarde true) | [bev-01](functionaliteiten/bev-01-meldingen-van-microsoft-ophalen.md) |
| BEV-02 | Meldingen van CVE.org ophalen voor de eigen fabrikanten | aan, achter `beveiliging.bot` (beginwaarde true) | [bev-02](functionaliteiten/bev-02-meldingen-van-cve-org-ophalen.md) |
| BEV-03 | Misbruik bijhouden uit CISA KEV | aan, achter `beveiliging.bot` (beginwaarde true) | [bev-03](functionaliteiten/bev-03-misbruik-bijhouden-uit-cisa-kev.md) |
| BEV-04 | Meldingen matchen op de documentatie: treffers per klant | aan; met de beginwaarden krijgt een treffer de stand `schaduw` | [bev-04](functionaliteiten/bev-04-meldingen-matchen-op-de-documentatie.md) |
| BEV-05 | De vervolgstap bij een treffer | aan | [bev-05](functionaliteiten/bev-05-de-vervolgstap-bij-een-treffer.md) |
| BEV-06 | Eén ticket per update bij klanten met contract | schaduw: alleen in de stand `aan`, de beginwaarden geven `schaduw` | [bev-06](functionaliteiten/bev-06-een-ticket-per-update.md) |
| BEV-07 | De lijst Beveiliging in Service | aan voor de eigenaar; voor het team alleen in de stand `aan` | [bev-07](functionaliteiten/bev-07-de-lijst-beveiliging-in-service.md) |
| BEV-08 | Offerte-concept bij een klant zonder contract | aan | [bev-08](functionaliteiten/bev-08-offerte-concept-zonder-contract.md) |
| BEV-09 | Een treffer wegzetten (Niet nodig) | aan | [bev-09](functionaliteiten/bev-09-een-treffer-wegzetten.md) |
| BEV-10 | Software en versie per apparaat lezen en zetten | aan, zonder vlag | [bev-10](functionaliteiten/bev-10-software-per-apparaat.md) |
| BEV-11 | Samenvatting van een melding door het model | aan, zonder vlag | [bev-11](functionaliteiten/bev-11-samenvatting-door-het-model.md) |
| BEV-12 | Belletje in de inbox bij een treffer | schaduw: alleen in de stand `aan` | [bev-12](functionaliteiten/bev-12-belletje-in-de-inbox.md) |
| BEV-13 | Dagmail aan de eigenaar | schaduw: achter `beveiliging.mail` (beginwaarde true) en alleen in de stand `aan` | [bev-13](functionaliteiten/bev-13-dagmail-aan-de-eigenaar.md) |
| BEV-14 | Mailvoorstel per klant aan het technisch contact | schaduw: achter `beveiliging.voorstel` (beginwaarde true) en alleen in de stand `aan` | [bev-14](functionaliteiten/bev-14-mailvoorstel-per-klant.md) |
| BEV-15 | Teammail bij een kritieke of misbruikte melding | schaduw: achter `beveiliging.teammail` (beginwaarde false) | [bev-15](functionaliteiten/bev-15-teammail-bij-kritiek-of-misbruikt.md) |
| BEV-16 | Open updates voor het tabblad Security van My DZT | schaduw: alleen in de stand `aan` | [bev-16](functionaliteiten/bev-16-open-updates-voor-my-dzt.md) |
| BEV-17 | De regel Beveiliging op Home van het portaal | aan | [bev-17](functionaliteiten/bev-17-regel-op-home.md) |
| BEV-18 | De schakelaars zetten op de server | aan | [bev-18](functionaliteiten/bev-18-de-schakelaars-zetten.md) |
| BEV-19 | De ronde van de bot en zijn drie standen | aan; beginstand `schaduw` | [bev-19](functionaliteiten/bev-19-de-ronde-en-de-standen.md) |

De beginwaarden van de vlaggen staan in `migraties/1435-securitybot.sql:71-74`, `migraties/1445-securitybot-melding.sql:28-30`, `migraties/1460-securitybot-voorstel-uit.sql:5-7` en `migraties/1485-securitybot-teammail.sql:21-23`. De stand van de vlaggen in productie is `[onbekend]`.

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Tabellen en eenheden | [gegevens.md](gegevens.md) |
| Wat de module altijd afdwingt of nooit doet | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Vlaggen en vaste grenzen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Andere modules, extern, Claude | [koppelingen.md](koppelingen.md) |
| Besluiten en wie ze nam | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen | [open-vragen.md](open-vragen.md) |
