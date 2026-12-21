# Module: Kantoor-motor

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Het Kantoor is het AI-team van de eigenaar: Chief (wat voorgaat), de Board (een raad van advies) en zeven medewerkers (secretaris, projectleider, sales, calculator, support, boekhouder, marketing), elk met een bureau vol meldingen uit de bronnen van het portaal en een eigen gesprek (`kantoor/kern.mjs:13-32`). Een achtergrondtaak laat het model antwoorden zonder gereedschap; elke actie die een medewerker of de code voorstelt, voert het Kantoor pas uit na Ja van de eigenaar. Daaromheen: Chief als assistent op Vandaag (opener, snelle antwoorden, vaste werkwoorden, notities en actiepunten, voorlezen), Zoek uit, meldingen, LinkedIn-leads en tips van de Strategy board. Het scherm is `#kantoor` in Command (`app.js:10340`); op het portaal gaat `#kantoor` naar Concepten (`app.js:121`). Alleen voor de eigenaar (`kantoor/routes.mjs:51`).

## Afbakening en bestanden

Erbij: het scherm Kantoor, `GET` en `POST /api/kantoor`, de motor en de meldronde, de keuringen, de bureaus en bronnen, Chief op Vandaag aan de serverkant, de stem, Zoek uit, de leads, de tips met `GET` en `POST /api/boardtips`, de ticket- en mailhulpen in `kantoor/linear.mjs` en `kantoor/motor.mjs`.

Niet erbij (zie [koppelingen](koppelingen.md)): het offertedossier, offerte binnen, de prijsaanvraag, feedback en kies je dashboard (module Kantoor-hulp); het Chief-gesprek en Open als scherm (module Vandaag en dag); de ketens in Notion (module Regels en ketens); Opvolgen en deals (module Kansen); Vraag DZT en de MCP (module Assistent en gesprek), ook Vraag DZT van oktober in `kantoor/vraag.mjs` met het tekstbestand `kantoor/dzt-voor-het-team.md` (sinds 21 december 2026, zie onder); DZT Mail (module Mail en communicatie); de tickets in DZT Service (module Werk).

Meer dan dertig functionaliteiten: ze staan in `functionaliteiten/` in acht groepen: `scherm/`, `gesprek/`, `chief/`, `acties/`, `motor/`, `leads/`, `tips/`, `overig/`.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `kantoor/routes.mjs` | `GET` en `POST /api/kantoor`: bureaus, gesprekken, opener, stem, beslissen, werkwoorden, idee, notities, actiepunten, rechten, lessen, leads, afwijzen | 704 |
| `kantoor/kern.mjs` | Het team, de bureaus (`bouwKantoor`), de briefing, de opener, snelle antwoorden, context, de keuringen (`keurAntwoord`, `keurEen`, `pasAan`, `keurBoard`), `mailRoep` | 915 |
| `kantoor/motor.mjs` | De motor (`kantoorTik`, `startKantoor`), de modelaanroepen, de prompts, Zoek uit, `doeZelf`, de meldronde, `vervalZaak`, mailconcepten | 1218 |
| `kantoor/bronnen.mjs` | Alles wat de bureaus en Chief lezen; alleen lezen | 544 |
| `kantoor/werkwoord.mjs` | Vaste werkwoorden, `kies`, `dagVan`, notities en actiepunten | 276 |
| `kantoor/linear.mjs` | Tickets in Linear en DZT Service: toewijzen, opmerking, statusvraag, `maakIssue`, lezers | 248 |
| `kantoor/leads.mjs` | LinkedIn-leads: keuren, importeren, uitsluiten, besluiten, markeren | 187 |
| `kantoor/tips.mjs` | Tips van de Strategy board: ronde, keuring, `GET` en `POST /api/boardtips` | 444 |
| `kantoor/zoekvraag.mjs` | De woordtoets van Zoek uit en Vraag DZT | 136 |
| `kantoor/zoekhook.mjs` | De hook die elke zoekvraag keurt | 19 |
| `kantoor/stem.mjs` | Voorlezen met de eigen stem | 83 |
| `kantoor/leveranciers.mjs` | De lijst van leveranciers (hoort elders, zie onder) | 29 |
| `kantoor/toets.mjs` | Moduletoets van het Kantoor | 1912 |
| `kantoor/toets-werkwoord.mjs` | Toets van de werkwoorden, notities en actiepunten | 554 |
| `kantoor/toets-tips.mjs` | Toets van de tips | 225 |
| `kantoor/toets-vraag.mjs` | Toets van Vraag DZT van oktober (`kantoor/vraag.mjs`, module Assistent en gesprek) en de zoekhook | 126 |
| `kantoor/toets-stem.mjs` | Toets van de stem | 70 |
| `scripts/kantoor-bericht.mjs` | `npm run kantoor:bericht`: een bericht van een medewerker in zijn gesprek zetten (KTM-49) | 18 |
| `scripts/kantoor-leads.mjs` | `npm run kantoor:leads`: LinkedIn-leads importeren, uitsluiten en na verbinden markeren (KTM-41, KTM-43) | 58 |
| `scripts/kantoor.mjs` | `npm run kantoor -- board-tips`: de tips van de Strategy board met de hand maken, ook met de flag uit (KTM-44) | 57 |
| `server.mjs` | Aansluiten van de routes (`:603-605`, `:977`, `:979`), de lezers (`:633-635`), de taken `kantoor`, `kantoor-opener` en `board-tips` (`:1816`, `:1826-1830`, `:2254-2260`), de opener voor de taak (`:1681-1683`), de stand voor de tips (`:1679`), de leveranciers laden (`:1709`), de agent mag `GET /api/boardtips` (`:380`), `boardTips` in `/api/ik` (`:660`) | 2411 (deel) |
| `app.js` | Het scherm Kantoor (`:9896-10622`), de doorsturing op het portaal (`:111-143`), het menu (`:543`), de kopie op het toestel (`:5088-5138`, `:6519`), de tipskaart (`:3576-3614`, `:4058-4061`) | 10624 (deel) |
| `mcp-tools.mjs` | De tool `board_tips` (`:406-414`) | 708 (deel) |
| `migraties/201`, `202`, `203`, `204`, `205`, `206`, `207`, `301`, `507`, `508`, `509`, `510`, `514`, `515`, `606`, `616`, `1587` | De tabellen, flags en verruimingen van deze module (zie [gegevens](gegevens.md)) | 339 samen |

Routes, taken en schermen van deze module in gedeelde bestanden: zie de rijen `server.mjs`, `app.js` en `mcp-tools.mjs` hierboven.

Gelezen, helemaal: alle niet-toetsbestanden in de bronnen (`kantoor/routes.mjs`, `kern.mjs`, `motor.mjs`, `bronnen.mjs`, `werkwoord.mjs`, `linear.mjs`, `leads.mjs`, `tips.mjs`, `vraag.mjs`, `zoekvraag.mjs`, `zoekhook.mjs`, `stem.mjs`, `leveranciers.mjs`), van `dzt-voor-het-team.md` alleen de eerste regels (strategie) en de migraties 201, 202, 203, 204, 205, 206, 508, 514, 515, 616, 1016; `scripts/kantoor-bericht.mjs` (21 december 2026). `kantoor/vraag.mjs`, `kantoor/dzt-voor-het-team.md` en migratie 1016 zijn bij het schrijven gelezen; ze horen sinds 21 december 2026 bij de module Assistent en gesprek, waar ze op 21 december 2026 helemaal zijn gelezen (zie onder).

Gelezen, deels: `server.mjs` (370-389, 596-660, 977-979, 1020, 1116, 1134-1141, 1676-1690, 1709, 1716, 1805-1830, 2250-2260 en de regels die op `kantoor` zoeken oplevert); `app.js` (110-143, 368, 380-395, 543, 3576-3614, 4056-4062, 5088-5096, 5135-5139, 5170, 6508-6520, 9896-9990 (koppen), 10340-10622 en de regels die op `api/kantoor`, `boardtips` en `api/vraag` zoeken oplevert); `mcp-tools.mjs` (400-415); `achtergrond.mjs` (36-41, 60); `hulp.mjs` (44-61); `push.mjs` (16); `werk/lezers.mjs` (17, 107-108); `producten.mjs` (10, 413, 440); `db.mjs` (1-40) en `package.json` (74-76) voor KTM-49; `scripts/kantoor.mjs` (1-57), `scripts/kantoor-leads.mjs` (kop); de migraties 207, 301, 504, 507, 509, 510, 606, 1065, 1091, 1344 op de regels over deze module; `docs/module-kantoor-opdracht.md` (1-37, 55-73, 89, 134-138); `CLAUDE.md` (765-874, 903-918, 1003-1007, 1960-1964); de toetsbestanden op de kopregels van de blokken.

Niet gelezen: de bestanden van Kantoor-hulp in `kantoor/`; `vandaag/`, `dag/`, `ketens/`, `opvolgen/`, `mail/` behalve de genoemde regels; `kantoor-kennis/` (buiten de repo); de plannen in `plannen/` waar de code naar verwijst (buiten de repo).

Bij het lezen bleek dat twee bestanden uit de bronnen vooral door andere modules gebruikt worden: `kantoor/leveranciers.mjs` (beheerd onder Producten, gebruikt door inkoop, orders, PO's, huisstijl en klanten) en `kantoor/vraag.mjs` (Vraag DZT van oktober, opgevolgd door `vraagdzt/` in de module Assistent en gesprek). `kantoor/leveranciers.mjs` staat hier kort beschreven (KTM-48); `kantoor/vraag.mjs` hoort sinds 21 december 2026 bij Assistent en gesprek (KTM-46 is een verwijzing naar ASS-50).

Er is geen bestand voor een onderwerp weggelaten: elk onderwerp uit het sjabloon geldt.

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `cc.eigenaar` én het e-mailadres van de eigenaar | Alles op `/api/kantoor`; de tips lezen en Maak todo en Niet nu | `kantoor/routes.mjs:51`, `kantoor/tips.mjs:415` |
| Rol admin | Krijgt `cc.eigenaar` in de migratie; zonder het adres van de eigenaar toch geen toegang | `migraties/201-kantoor.sql:5`, `kantoor/routes.mjs:51` |
| Agent (de koppeling van Claude, rechten `cc.eigenaar` en `mail.gebruiken`) | Alleen `GET /api/boardtips`; niet `POST /api/boardtips`, niet `/api/kantoor` | `server.mjs:377-380`, `kantoor/tips.mjs:421` |
| Een AI-medewerker | Alleen voorstellen wat in `ACTIES` bij hem staat en niet op uit gezet is | `kantoor/kern.mjs:441-480`, `kantoor/routes.mjs:156-157` |

Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

## Functionaliteiten

### Het scherm Kantoor (`functionaliteiten/scherm/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KTM-01 | Het scherm Kantoor met drie weergaven | aan; op het portaal doorgestuurd | [ktm-01-het-scherm-kantoor-met-drie-weergaven.md](functionaliteiten/scherm/ktm-01-het-scherm-kantoor-met-drie-weergaven.md) |
| KTM-02 | De bureaus van de medewerkers | aan | [ktm-02-de-bureaus-van-de-medewerkers.md](functionaliteiten/scherm/ktm-02-de-bureaus-van-de-medewerkers.md) |
| KTM-03 | De briefing van Chief | aan | [ktm-03-de-briefing-van-chief.md](functionaliteiten/scherm/ktm-03-de-briefing-van-chief.md) |
| KTM-04 | Een melding afwijzen of terughalen | aan | [ktm-04-een-melding-afwijzen-of-terughalen.md](functionaliteiten/scherm/ktm-04-een-melding-afwijzen-of-terughalen.md) |
| KTM-05 | Van je bureau gehaald en openhouden | flag `kantoor.afgehandeld` (false) | [ktm-05-van-je-bureau-gehaald-en-openhouden.md](functionaliteiten/scherm/ktm-05-van-je-bureau-gehaald-en-openhouden.md) |
| KTM-06 | Rechten per medewerker en de meting | aan | [ktm-06-rechten-per-medewerker-en-de-meting.md](functionaliteiten/scherm/ktm-06-rechten-per-medewerker-en-de-meting.md) |
| KTM-07 | Lessen vastleggen en weghalen | aan; voorstel alleen met `kantoor.motor` | [ktm-07-lessen-vastleggen-en-weghalen.md](functionaliteiten/scherm/ktm-07-lessen-vastleggen-en-weghalen.md) |
| KTM-08 | De trechter van vier weken | aan | [ktm-08-de-trechter-van-vier-weken.md](functionaliteiten/scherm/ktm-08-de-trechter-van-vier-weken.md) |
| KTM-09 | Zet antwoord klaar | aan; uitvoeren met `kantoor.motor` | [ktm-09-zet-antwoord-klaar.md](functionaliteiten/scherm/ktm-09-zet-antwoord-klaar.md) |

### Het gesprek met het team (`functionaliteiten/gesprek/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KTM-10 | Een bericht aan een medewerker | flag `kantoor.motor` (false) | [ktm-10-een-bericht-aan-een-medewerker.md](functionaliteiten/gesprek/ktm-10-een-bericht-aan-een-medewerker.md) |
| KTM-11 | Groepschat: wie het betreft | flag `kantoor.motor` (false) | [ktm-11-groepschat-wie-het-betreft.md](functionaliteiten/gesprek/ktm-11-groepschat-wie-het-betreft.md) |
| KTM-12 | Een vraag over één zaak | aan; antwoord met `kantoor.motor` | [ktm-12-een-vraag-over-een-zaak.md](functionaliteiten/gesprek/ktm-12-een-vraag-over-een-zaak.md) |
| KTM-13 | Antwoord woord voor woord | aan | [ktm-13-antwoord-woord-voor-woord.md](functionaliteiten/gesprek/ktm-13-antwoord-woord-voor-woord.md) |
| KTM-14 | Eén gesprek licht lezen | aan | [ktm-14-een-gesprek-licht-lezen.md](functionaliteiten/gesprek/ktm-14-een-gesprek-licht-lezen.md) |
| KTM-15 | Ja, Aanpassen of Nee op een voorstel | aan | [ktm-15-ja-aanpassen-of-nee-op-een-voorstel.md](functionaliteiten/gesprek/ktm-15-ja-aanpassen-of-nee-op-een-voorstel.md) |
| KTM-16 | Chief zet werk uit bij het team | aan, zonder Ja | [ktm-16-chief-zet-werk-uit-bij-het-team.md](functionaliteiten/gesprek/ktm-16-chief-zet-werk-uit-bij-het-team.md) |
| KTM-17 | Nieuwe mail en het team kijkt mee | aan | [ktm-17-nieuwe-mail-en-het-team-kijkt-mee.md](functionaliteiten/gesprek/ktm-17-nieuwe-mail-en-het-team-kijkt-mee.md) |
| KTM-18 | De Board | flag `kantoor.motor` (false) | [ktm-18-de-board.md](functionaliteiten/gesprek/ktm-18-de-board.md) |
| KTM-19 | Daglimiet en teller | aan | [ktm-19-daglimiet-en-teller.md](functionaliteiten/gesprek/ktm-19-daglimiet-en-teller.md) |
| KTM-20 | Zoek uit | flag `kantoor.motor` (false) | [ktm-20-zoek-uit.md](functionaliteiten/gesprek/ktm-20-zoek-uit.md) |
| KTM-49 | Een bericht van buiten in het gesprek van een medewerker | aan (script) | [ktm-49-een-bericht-van-buiten-in-het-gesprek-van-een-medewerker.md](functionaliteiten/gesprek/ktm-49-een-bericht-van-buiten-in-het-gesprek-van-een-medewerker.md) |

### Chief als assistent (`functionaliteiten/chief/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KTM-21 | De opener van Chief | aan | [ktm-21-de-opener-van-chief.md](functionaliteiten/chief/ktm-21-de-opener-van-chief.md) |
| KTM-22 | Snelle antwoorden uit code | aan | [ktm-22-snelle-antwoorden-uit-code.md](functionaliteiten/chief/ktm-22-snelle-antwoorden-uit-code.md) |
| KTM-23 | De stand als context voor Chief | aan | [ktm-23-de-stand-als-context-voor-chief.md](functionaliteiten/chief/ktm-23-de-stand-als-context-voor-chief.md) |
| KTM-24 | De dagzin van het model | uit (`metDagzin` niet gezet) | [ktm-24-de-dagzin-van-het-model.md](functionaliteiten/chief/ktm-24-de-dagzin-van-het-model.md) |
| KTM-25 | Voorlezen met een eigen stem | aan als het stemmodel er staat | [ktm-25-voorlezen-met-een-eigen-stem.md](functionaliteiten/chief/ktm-25-voorlezen-met-een-eigen-stem.md) |
| KTM-26 | Vaste werkwoorden bij Chief | aan | [ktm-26-vaste-werkwoorden-bij-chief.md](functionaliteiten/chief/ktm-26-vaste-werkwoorden-bij-chief.md) |
| KTM-27 | Werkwoordknop bij een rij van Open | aan | [ktm-27-werkwoordknop-bij-een-rij-van-open.md](functionaliteiten/chief/ktm-27-werkwoordknop-bij-een-rij-van-open.md) |
| KTM-28 | Idee als privé notitie | aan | [ktm-28-idee-als-prive-notitie.md](functionaliteiten/chief/ktm-28-idee-als-prive-notitie.md) |
| KTM-29 | Notities bij een meeting | aan | [ktm-29-notities-bij-een-meeting.md](functionaliteiten/chief/ktm-29-notities-bij-een-meeting.md) |
| KTM-30 | Actiepunten uit meetingnotities | flag `kantoor.motor` (false) | [ktm-30-actiepunten-uit-meetingnotities.md](functionaliteiten/chief/ktm-30-actiepunten-uit-meetingnotities.md) |

### Wat Ja uitvoert (`functionaliteiten/acties/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KTM-31 | Ticketacties: toewijzen, opmerking, statusvraag en laat | aan; Service of Linear via `werk.schrijver` | [ktm-31-ticketacties-toewijzen-opmerking-statusvraag-laat.md](functionaliteiten/acties/ktm-31-ticketacties-toewijzen-opmerking-statusvraag-laat.md) |
| KTM-32 | Mailconcepten: opvolgen, betaalherinnering en taakmail | aan | [ktm-32-mailconcepten-opvolgen-herinnering-taakmail.md](functionaliteiten/acties/ktm-32-mailconcepten-opvolgen-herinnering-taakmail.md) |
| KTM-33 | Ketenacties: afvinken en nieuwe stap | aan | [ktm-33-ketenacties-afvinken-en-nieuwe-stap.md](functionaliteiten/acties/ktm-33-ketenacties-afvinken-en-nieuwe-stap.md) |
| KTM-34 | Dealacties: volgende stap en opvolgconcept | aan; deals via `cc.opvolgen` (false) | [ktm-34-dealacties-volgende-stap-en-opvolgconcept.md](functionaliteiten/acties/ktm-34-dealacties-volgende-stap-en-opvolgconcept.md) |
| KTM-35 | Acties op Open: klaar, todo, rust, plan in, herinnering en doorzetten | aan | [ktm-35-acties-op-open-klaar-todo-rust-plan-in-herinnering-doorzetten.md](functionaliteiten/acties/ktm-35-acties-op-open-klaar-todo-rust-plan-in-herinnering-doorzetten.md) |

### De motor en de meldingen (`functionaliteiten/motor/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KTM-36 | De motor: wachtrij en tik | flag `kantoor.motor` (false) | [ktm-36-de-motor-wachtrij-en-tik.md](functionaliteiten/motor/ktm-36-de-motor-wachtrij-en-tik.md) |
| KTM-37 | Meldingen: nieuwe vraag en nieuw ticket | flag `kantoor.meldingen` (false) | [ktm-37-meldingen-nieuwe-vraag-en-nieuw-ticket.md](functionaliteiten/motor/ktm-37-meldingen-nieuwe-vraag-en-nieuw-ticket.md) |
| KTM-38 | Overige meldingen in de meldronde | flags per melding; pushes gaan niet | [ktm-38-overige-meldingen-in-de-meldronde.md](functionaliteiten/motor/ktm-38-overige-meldingen-in-de-meldronde.md) |
| KTM-39 | Voorstellen laten vervallen bij een afgehandelde mail | aan | [ktm-39-voorstellen-laten-vervallen-bij-een-afgehandelde-mail.md](functionaliteiten/motor/ktm-39-voorstellen-laten-vervallen-bij-een-afgehandelde-mail.md) |
| KTM-40 | Modelaanroep zonder gereedschap | aan | [ktm-40-modelaanroep-zonder-gereedschap.md](functionaliteiten/motor/ktm-40-modelaanroep-zonder-gereedschap.md) |

### LinkedIn-leads (`functionaliteiten/leads/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KTM-41 | LinkedIn-leads importeren en uitsluiten | aan (script) | [ktm-41-leads-importeren-en-uitsluiten.md](functionaliteiten/leads/ktm-41-leads-importeren-en-uitsluiten.md) |
| KTM-42 | Leads keuren | aan | [ktm-42-leads-keuren.md](functionaliteiten/leads/ktm-42-leads-keuren.md) |
| KTM-43 | Lead na verbinden | aan (script en knoppen) | [ktm-43-lead-na-verbinden.md](functionaliteiten/leads/ktm-43-lead-na-verbinden.md) |

### Tips van de Strategy board (`functionaliteiten/tips/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KTM-44 | Tips van de Strategy board maken | flag `board.tips` (false) | [ktm-44-tips-van-de-strategy-board-maken.md](functionaliteiten/tips/ktm-44-tips-van-de-strategy-board-maken.md) |
| KTM-45 | Tips lezen, Maak todo en Niet nu | flag `board.tips` (false) | [ktm-45-tips-lezen-maak-todo-en-niet-nu.md](functionaliteiten/tips/ktm-45-tips-lezen-maak-todo-en-niet-nu.md) |

### Overig (`functionaliteiten/overig/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KTM-46 | Vraag DZT voor het team (versie van oktober) | verplaatst naar ASS-50 | [ktm-46-vraag-dzt-voor-het-team-oktober.md](functionaliteiten/overig/ktm-46-vraag-dzt-voor-het-team-oktober.md) |
| KTM-47 | Ticket- en mailhulpen voor andere modules | aan | [ktm-47-ticket-en-mailhulpen-voor-andere-modules.md](functionaliteiten/overig/ktm-47-ticket-en-mailhulpen-voor-andere-modules.md) |
| KTM-48 | De lijst van leveranciers | aan | [ktm-48-de-lijst-van-leveranciers.md](functionaliteiten/overig/ktm-48-de-lijst-van-leveranciers.md) |
## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Offline en toestellen | [offline-en-toestellen.md](offline-en-toestellen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/kantoor-bericht.mjs` | `uitrol-en-bewaking` | 0 | 1 |
| `scripts/kantoor-leads.mjs` | `uitrol-en-bewaking` | 2 | 1 |
| `scripts/kantoor.mjs` | `uitrol-en-bewaking` | 1 | 1 |

`scripts/kantoor-bericht.mjs`: Beschreven op 21 december 2026 in KTM-49.

**Vertrokken (21 december 2026):** besluit Losseny, 21 december 2026 (*"alles klopt"* op het advies van Claude). `kantoor/vraag.mjs` en `kantoor/dzt-voor-het-team.md` horen niet meer bij deze module maar bij Assistent en gesprek. Het is de oudere Vraag DZT van oktober; de opvolger in `vraagdzt/` en het beheerscript `scripts/vraag.mjs` staan daar al. Zo staan de oude en de nieuwe Vraag DZT bij elkaar. De beschrijving staat nu in [ASS-50](../assistent-en-gesprek/functionaliteiten/vraag-dzt/ass-50-vraag-dzt-voor-het-team-van-oktober.md); KTM-46 is alleen nog een verwijzing (besluit Losseny, 21 december 2026: na een verplaatsing wordt de oude beschrijving weggehaald). De tabel onder Afbakening en bestanden, Wie mag wat en de lijst van functionaliteiten zijn daarop aangepast; ook [koppelingen](koppelingen.md) en [toetsen](toetsen.md). Het toetsbestand `kantoor/toets-vraag.mjs` en de woordtoets `kantoor/zoekvraag.mjs` blijven bij deze module. In de andere onderwerpbestanden van deze module staat bij de regels over `kantoor/vraag.mjs` dat het bestand verplaatst is.
