# Module: Care

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap.
Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Care is het onderhoudscontract met een klant: een vast bedrag per maand, kwartaal of jaar met inbegrepen uren; wat erboven valt, is meerwerk. De module legt contracten vast, rekent het verbruik van de bundel uit en maakt een factuurvoorstel met termijnen en meerwerk (scherm in Sales, Facturen, sectie Care-contracten). Daaromheen staan de Care-reis, een kalender per contract die mailvoorstellen, tickets en rijen op Open klaarzet (op de klantkaart in Command). Verder is er het Care-rapport per maand of kwartaal: een concept uit de database met tekst van het model, nagelopen door de techneut, goedgekeurd door de eigenaar en als PDF op de klantkaart en in My DZT gezet (eigen pagina `/carerapport`). Mails aan de klant over Care gaan via de relay, alleen op de knop van de eigenaar of met een eigen schakelaar.

## Afbakening en bestanden

Erbij: Care-contracten (maken, wijzigen, beëindigen, verbruik, factuurvoorstel), het contract bij akkoord en het doorloopmenu voor zover ze `POST /api/care` en `GET /api/carestart/:id` gebruiken, de Care-reis (kalender, ronde, mailvoorstellen, tickets, afvinken), de onboardingmails van Neryx, het Care-rapport (ronde, gegevens, tekst van het model, bewerken, poort, controleren, goedkeuren, heropenen, PDF, techneut en vorm), de klaar-mail en de welkomstmail via de relay.

Niet erbij (zie [koppelingen](koppelingen.md)): de factuur zelf en het urenvoorstel (facturen), het akkoord op een offerte (offertes), de klantkaart als geheel en de gouden rand (klanten, command), My DZT en de keuze per maand of kwartaal door de klant (klantportaal), de regels op Open (regels-en-ketens), Care bovenaan in Werk en terugkerende tickets (service), Care Plus van Milestone (project-uitvoering, `licentie/`), het versturen van mail in DZT Mail (mail-kern, mail-weging-en-concepten).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `care.mjs` | Contracten: routes, periodes, verdeling over bundel en meerwerk, te factureren, factuurvoorstel, de reis op de klantkaart, afvinken | 258 |
| `care/reis.mjs` | De kalender van de Care-reis, `teDoen`, vaste mail- en tickettekst | 96 |
| `care/ronde.mjs` | De ronde van de Care-reis en `zetKlaar` | 100 |
| `care/onboardingmail.mjs` | De onboardingmails van Neryx (welkom en achter de schermen) | 141 |
| `care/rapport.mjs` | Het Care-rapport: periodes, vaste teksten, mails, gegevens, poort, PDF, tekst van het model, de twee rondes en de routes | 646 |
| `care/rapport-scherm.js` | Het scherm `/carerapport` | 192 |
| `care/rapport.html` | De pagina van `/carerapport` | 34 |
| `care/rapport.css` | De huisstijl van de PDF | 201 |
| `care/toets.mjs` | Toets van de Care-reis | 207 |
| `care/toets-rapport.mjs` | Toets van het Care-rapport | 313 |
| `server.mjs` | Imports, sloten per host, `EIGENAAR`, `GELD_RECHT`, inhaken van de routes, de relay, de statische paden, de drie taken | 2411 (deel) |
| `sales/schermen.js` | Facturen, sectie Care-contracten en het venster; het blok Care-contract bij akkoord | 2238 (deel) |
| `portaal/portaal.js` | Het doorloopmenu Care-klant maken | 2827 (deel) |
| `app.js` | Klantkaart, blok Care-reis met de rapporten | 10624 (deel) |
| `migraties/023-care-contracten.sql` | `care_contract`, de reservering op `factuur_regel` | 23 |
| `migraties/1134-care-reis.sql` | Velden van de reis, `care_moment`, twee flags | 46 |
| `migraties/1221-care-rapport.sql` | Techneut en vorm, `care_rapport`, flag `care.rapport` | 47 |
| `migraties/1227-care-factuurklant.sql` | `factuur_klant_id` | 4 |
| `migraties/1310-care-maand-en-mail.sql` | Rapport per maand, `care_mail`, flag `care.mail` | 41 |
| `migraties/1311-care-mail-auto.sql` | Flag `care.mail.auto` | 5 |
| `migraties/1335-care-onboarding.sql` | Moment `achterschermen`, `mail_drafts.body_html` | 12 |

Routes, taken en schermen van deze module in gedeelde bestanden: de routes in `care.mjs` en `care/rapport.mjs` worden in `server.mjs:650`, `server.mjs:965-966` ingehaakt en via `careContract` doorgegeven aan Sales (`server.mjs:924`); de sloten per host staan in `server.mjs:267-268` en `server.mjs:300`; de statische paden in `server.mjs:1229`; de taken `care-reis`, `care-rapport` en `care-rapport-tekst` in `server.mjs:2173-2191` en `server.mjs:2200`. Schermen buiten de eigen bestanden: `sales/schermen.js:196-229`, `sales/schermen.js:1830-1891`, `portaal/portaal.js:1511-1576`, `portaal/portaal.js:2802`, `app.js:9012-9035`.

Gelezen, helemaal: `care.mjs`, `care/reis.mjs`, `care/ronde.mjs`, `care/onboardingmail.mjs`, `care/rapport.mjs`, `care/rapport-scherm.js`, `care/rapport.html`, de zeven migraties hierboven.

Gelezen, deels: `care/rapport.css` (kop); `care/toets.mjs` en `care/toets-rapport.mjs` (kopregels van de blokken); `toets.mjs` (836-880, 2960-2974); `server.mjs` (60, 136, 144, 260-340, 645-652, 870-930, 960-968, 1138-1166 via zoeken, 1225-1232, 1755-1765, 1817, 2165-2205, 2262); `sales/schermen.js` (196-240, 1040-1052, 1476-1482, 1540-1548, 1790-1891); `portaal/portaal.js` (1500-1576, 2802); `app.js` (9005-9040, 9120-9128 via zoeken); `sales.mjs` (318-332); `regels/routes.mjs` (20-40, 66-68); `regels/kern.mjs` (60-95, 145-170); `facturen.mjs` (78-90; de regels 180, 545 en 702 via zoeken); `werk/routes.mjs` (338-348); `werk/kern.mjs` (17, 459-460); `vandaag/open.mjs` (372-378, 397, 545); `klantportaal/routes.mjs` (regels met `care` via zoeken); `achtergrond.mjs:47`; `package.json` (18, 156-157); `CLAUDE.md` (284, 714-727, 3133-3195 en de regels die op Care zoeken oplevert).

Niet gelezen: `hulp.mjs`, `factuur_pdf.mjs`, `klantportaal/klantmail.mjs`, `mail/concepten.mjs`, `mail/gmail-dienst.mjs`, `werk/spiegel.mjs` (behalve regel 22), `dzt-schil.js`, de overige bestanden uit [koppelingen](koppelingen.md) (alleen op de genoemde regels) en de plannen in `plannen/` (buiten de repo).

Offline en toestellen: geen bestand, want de module bewaart niets op het toestel en heeft geen wachtrij (`care/rapport-scherm.js:39-40`).

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `factuur.lezen` | Contracten met verbruik lezen; de Care-reis op de klantkaart lezen; het contract bij een ticket zien | `care.mjs:71`, `care.mjs:123`, `care.mjs:199`, `app.js:9013`, `werk/routes.mjs:341` |
| `factuur.schrijven` | Een contract maken, wijzigen of beëindigen; het doorloopmenu; een factuurvoorstel; een moment afvinken | `care.mjs:72`, `care.mjs:142`, `care.mjs:150`, `care.mjs:171`, `care.mjs:226`, `care.mjs:234` |
| Alleen het account van de eigenaar houdt `factuur.*` | Rechten die met `factuur.` beginnen vallen weg voor ieder ander account, ook een andere admin of finance | `server.mjs:320-322`, `server.mjs:524` |
| De eigenaar (`cc.eigenaar` en het e-mailadres van `EIGENAAR`, niet het agent-account) | Rapporten goedkeuren, heropenen, zelf maken; techneut en vorm per contract; de klaar-mail en de welkomstmail; de contracten en het team in de lijst | `care/rapport.mjs:453`, `care/rapport.mjs:510-515`, `care/rapport.mjs:523`, `care/rapport.mjs:532`, `care/rapport.mjs:542`, `care/rapport.mjs:560`, `care/rapport.mjs:599`, `care/rapport.mjs:627`, `care/rapport.mjs:636`, `server.mjs:316` (adres niet overgenomen) |
| De vaste techneut van het contract | Het rapport lezen, bewerken, de PDF bekijken en op Gecontroleerd zetten | `care/rapport.mjs:461`, `care/rapport.mjs:571`, `care/rapport.mjs:585` |
| Wie het ticket van het rapport op zijn naam heeft | Hetzelfde als de techneut | `care/rapport.mjs:457`, `care/rapport.mjs:461` |
| Het agent-account | Geen enkel rapport (404) | `care/rapport.mjs:463`, `care/rapport.mjs:505` |
| Host van het portaal | `/carerapport`, `/api/carerapporten` en `/api/carecontract` staan in de lijst voor iedereen; de vier contractroutes alleen voor de eigenaar; `/api/carereis` staat in geen van beide | `server.mjs:267-268`, `server.mjs:300` |
| De rol stagiair op `app.dztechnologies.dev` | Geen Care-route in `STAGIAIR_ROUTES` | `server.mjs:327-337` |

## Functionaliteiten

Eén bestand per functionaliteit, in vier groepen onder `functionaliteiten/`: `contracten/` (CAR-01 tot en met CAR-09), `reis/` (CAR-10 tot en met CAR-17), `rapport/` (CAR-18 tot en met CAR-30) en `mail/` (CAR-31 tot en met CAR-33).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| CAR-01 | Care-contracten lezen met verbruik en te factureren | aan | [car-01](functionaliteiten/contracten/car-01-care-contracten-lezen-met-verbruik-en-te-factureren.md) |
| CAR-02 | Een Care-contract maken | aan | [car-02](functionaliteiten/contracten/car-02-een-care-contract-maken.md) |
| CAR-03 | Care-contract bij akkoord op een Care-offerte | aan | [car-03](functionaliteiten/contracten/car-03-care-contract-bij-akkoord-op-een-care-offerte.md) |
| CAR-04 | Doorloopmenu Care-klant maken | aan | [car-04](functionaliteiten/contracten/car-04-doorloopmenu-care-klant-maken.md) |
| CAR-05 | Een Care-contract wijzigen of beëindigen | aan | [car-05](functionaliteiten/contracten/car-05-een-care-contract-wijzigen-of-beeindigen.md) |
| CAR-06 | Contact, proef, certificaat en techneut bij een contract | aan | [car-06](functionaliteiten/contracten/car-06-contact-proef-certificaat-en-techneut-bij-een-contract.md) |
| CAR-07 | Verbruik van de bundel en meerwerk berekenen | aan (geen scherm) | [car-07](functionaliteiten/contracten/car-07-verbruik-van-de-bundel-en-meerwerk-berekenen.md) |
| CAR-08 | Factuurvoorstel: termijnen en meerwerk | aan | [car-08](functionaliteiten/contracten/car-08-factuurvoorstel-termijnen-en-meerwerk.md) |
| CAR-09 | Care-uren buiten het gewone urenvoorstel | aan (geen scherm) | [car-09](functionaliteiten/contracten/car-09-care-uren-buiten-het-gewone-urenvoorstel.md) |
| CAR-10 | De kalender van de Care-reis | aan (rekenregel) | [car-10](functionaliteiten/reis/car-10-de-kalender-van-de-care-reis.md) |
| CAR-11 | De ronde van de Care-reis | schaduw (flag `care.reis` false, `care.reis.schaduw` true) | [car-11](functionaliteiten/reis/car-11-de-ronde-van-de-care-reis.md) |
| CAR-12 | Mailvoorstellen van de reis in Command | flag `care.reis` (false) | [car-12](functionaliteiten/reis/car-12-mailvoorstellen-van-de-reis-in-command.md) |
| CAR-13 | Tickets van de reis in Service | flag `care.reis` (false) en `werk.schrijver` | [car-13](functionaliteiten/reis/car-13-tickets-van-de-reis-in-service.md) |
| CAR-14 | Momenten op Open | aan in regels; rijen alleen met `care.reis` | [car-14](functionaliteiten/reis/car-14-momenten-op-open.md) |
| CAR-15 | De Care-reis op de klantkaart | aan | [car-15](functionaliteiten/reis/car-15-de-care-reis-op-de-klantkaart.md) |
| CAR-16 | Een moment afvinken | aan | [car-16](functionaliteiten/reis/car-16-een-moment-afvinken.md) |
| CAR-17 | De onboardingmails van Neryx | aan als tekst; flag `care.reis` (false) | [car-17](functionaliteiten/reis/car-17-de-onboardingmails-van-neryx.md) |
| CAR-18 | Elke periode vanzelf een concept van het rapport | flag `care.rapport` (true); ticket met `werk.schrijver` | [car-18](functionaliteiten/rapport/car-18-elke-periode-vanzelf-een-concept-van-het-rapport.md) |
| CAR-19 | De gegevens van het rapport verzamelen | aan (geen scherm) | [car-19](functionaliteiten/rapport/car-19-de-gegevens-van-het-rapport-verzamelen.md) |
| CAR-20 | De tekst door het model | flag `care.rapport` (true) | [car-20](functionaliteiten/rapport/car-20-de-tekst-door-het-model.md) |
| CAR-21 | De lijst van rapporten | aan | [car-21](functionaliteiten/rapport/car-21-de-lijst-van-rapporten.md) |
| CAR-22 | Zelf een concept maken | aan | [car-22](functionaliteiten/rapport/car-22-zelf-een-concept-maken.md) |
| CAR-23 | Een rapport lezen en bewerken | aan | [car-23](functionaliteiten/rapport/car-23-een-rapport-lezen-en-bewerken.md) |
| CAR-24 | De poort en de vorm van de inhoud | aan | [car-24](functionaliteiten/rapport/car-24-de-poort-en-de-vorm-van-de-inhoud.md) |
| CAR-25 | Op Gecontroleerd zetten | aan | [car-25](functionaliteiten/rapport/car-25-op-gecontroleerd-zetten.md) |
| CAR-26 | Goedkeuren: de PDF op de klantkaart | aan | [car-26](functionaliteiten/rapport/car-26-goedkeuren-de-pdf-op-de-klantkaart.md) |
| CAR-27 | Een rapport heropenen | aan | [car-27](functionaliteiten/rapport/car-27-een-rapport-heropenen.md) |
| CAR-28 | De PDF bekijken | aan | [car-28](functionaliteiten/rapport/car-28-de-pdf-bekijken.md) |
| CAR-29 | Techneut en aanspreekvorm per contract | aan | [car-29](functionaliteiten/rapport/car-29-techneut-en-aanspreekvorm-per-contract.md) |
| CAR-30 | Het scherm /carerapport | aan | [car-30](functionaliteiten/rapport/car-30-het-scherm-carerapport.md) |
| CAR-31 | De klaar-mail versturen | schaduw (flag `care.mail`, false) | [car-31](functionaliteiten/mail/car-31-de-klaar-mail-versturen.md) |
| CAR-32 | Vanzelf versturen bij goedkeuren | flag `care.mail.auto` (false) en `care.mail` (false) | [car-32](functionaliteiten/mail/car-32-vanzelf-versturen-bij-goedkeuren.md) |
| CAR-33 | De welkomstmail bekijken en versturen | schaduw (flag `care.mail`, false) | [car-33](functionaliteiten/mail/car-33-de-welkomstmail-bekijken-en-versturen.md) |

De 19 routes van de module en waar ze staan:

| Route | Bestand en regel | Functionaliteit |
|---|---|---|
| `GET /api/care` | `care.mjs:122` | CAR-01 |
| `GET /api/carestart/:id` | `care.mjs:141` | CAR-04 |
| `POST /api/care` | `care.mjs:149` | CAR-02, CAR-03, CAR-04, CAR-06 |
| `PUT /api/care/:id` | `care.mjs:169` | CAR-05, CAR-06 |
| `GET /api/carereis` | `care.mjs:198` | CAR-15 |
| `POST /api/carereis/:id/klaar` | `care.mjs:225` | CAR-16 |
| `POST /api/care/:id/voorstel` | `care.mjs:233` | CAR-08 |
| `GET /api/carerapporten` | `care/rapport.mjs:504` | CAR-21 |
| `GET /api/carerapporten/:id` | `care/rapport.mjs:517` | CAR-23 |
| `POST /api/carerapporten/:id/verstuur` | `care/rapport.mjs:522` | CAR-31 |
| `GET /api/carecontract/:id/welkom` | `care/rapport.mjs:531` | CAR-33 |
| `POST /api/carecontract/:id/welkom` | `care/rapport.mjs:541` | CAR-33 |
| `GET /api/carerapporten/:id/pdf` | `care/rapport.mjs:550` | CAR-28 |
| `POST /api/carerapporten` | `care/rapport.mjs:559` | CAR-22 |
| `PUT /api/carerapporten/:id` | `care/rapport.mjs:571` | CAR-23 |
| `POST /api/carerapporten/:id/gecontroleerd` | `care/rapport.mjs:585` | CAR-25 |
| `POST /api/carerapporten/:id/goedkeuren` | `care/rapport.mjs:598` | CAR-26, CAR-32 |
| `POST /api/carerapporten/:id/heropen` | `care/rapport.mjs:626` | CAR-27 |
| `POST /api/carerapporten/:id/contract` | `care/rapport.mjs:635` | CAR-29 |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Achtergrondtaken | [achtergrondtaken.md](achtergrondtaken.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.
