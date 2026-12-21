# Module: Declaraties

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Een medewerker legt per dag een bon vast: soort, omschrijving, bedrag inclusief btw (btw apart is optioneel), waarmee betaald, eventueel een project en een foto of PDF (`declaraties.mjs:1-5`). Privé voorgeschoten is te vergoeden; met Amex betaald wordt aan de afschrijving gekoppeld; een ingediende week ligt vast (`declaraties.mjs:3-4`). Sinds 27 november 2026 beoordeelt een regel de privébonnen van medewerkers (vanzelf akkoord tot een grens per dag, de rest wacht op de eigenaar), krijgt de eigenaar een dagmail en gaat één keer per verloningsmaand een bundel per mail naar twee vaste ontvangers (`declaraties/bundel.mjs:1-17`). De schermen staan in Mijn uren van Command (`app.js:1885-1955`), in de Uren-app (`urenapp/urenapp.js:211-276`), op de tab Reiskosten van een project in Werk (`werk/scherm.js:3907-3931`), in het blok Bonnen: akkoord van Ritten en bonnen (`ritten/schermen.js:149-173`) en in Instellingen › Tarieven van Command (`app.js:3172-3176`).

## Afbakening en bestanden

Erbij: de bon (lezen, inleveren, aanpassen, weghalen, bestand bekijken, corrigeren), de parkeerbon bij een rit (de kant van de bon), het bevestigen van een concept, de opslag op doorbelaste bonnen, de lijst van door te belasten bonnen, het akkoord tot de grens per dag, het scherm Bonnen: akkoord, de dagmail, de declaratiebundel en het commando om de bundel in te stellen.

Niet erbij (zie [koppelingen](koppelingen.md)): het maandoverzicht Ritten en bonnen, de salarisexport, Amex koppelen en de reiskosten per project (module Ritten en reiskosten); het maken van concept-declaraties na een buitenlandreis (module Ritten en reiskosten, RIT-27); het factuurvoorstel (module Facturen); de payroll-ronde (module Payroll); AMEX per periode en de AMEX-mail (module Bank en AMEX); het weekslot, indienen en goedkeuren (module Uren); de opbouw van Command en de wachtrij als geheel (module Command); het menu (module Schil).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `declaraties.mjs` | Routes van de bon en van de opslag (`maakDeclaratieRoutes`); `SOORT`, `bonOpslag`, `doorbelastBedrag`, `openBonnen` | 158 |
| `declaraties/bundel.mjs` | De regel (`beoordeel`, `herbeoordeel`), de dagmail, de bundel (`bundelRonde`), de routes Bonnen: akkoord (`maakBonAkkoordRoutes`) en het commando op de pc | 257 |
| `declaraties/toets.mjs` | Toets van `declaraties/bundel.mjs` | 186 |
| `server.mjs` | Imports, `UREN_PAD`, routes in de router, grootte van de body, de taak `declaratie-bundel`, de relay | 2411 (deel) |
| `app.js` | Bonnen in Mijn uren, het bonvenster, de parkeerbon in het ritvenster, de opslagkaart, de wachtrij | 10624 (deel) |
| `urenapp/urenapp.js` | Bonnen in Mijn week van de Uren-app | 1717 (deel) |
| `ritten/schermen.js` | Het blok Bonnen: akkoord en de correctie van een bon | 262 (deel) |
| `werk/scherm.js` | Kosten toevoegen op de tab Reiskosten | 5067 (deel) |
| `toets.mjs` | Toetsen van de bon, de correctie, de opslag en de parkeerbon | 3108 (deel) |
| `migraties/019-declaraties.sql` | `declaratie`, recht `decl.eigen` | 29 |
| `migraties/025-bonnen-doorbelasten.sql` | `factuur_regel.declaratie_id` | 8 |
| `migraties/028-rit-parkeerbon.sql` | `declaratie.rit_id` | 6 |
| `migraties/1270-reiskosten-buitenland.sql` | soorten `vlucht` en `dagvergoeding`, `concept`, `bron`, `reis_id` (deel) | 66 |
| `migraties/1321-declaratie-akkoord.sql` | `akkoord`, `akkoord_door`, `akkoord_op`, `declaratie_bundel`, instellingen | 38 |
| `migraties/1325-reiskosten-tab.sql` | soort `verzending` (deel) | 29 |
| `migraties/1350-verbeterpunten-indexen.sql` | twee indexen op `declaratie` (deel) | 16 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:46-47` (imports), `server.mjs:239` (`UREN_PAD`), `server.mjs:953-954` (routes in de router), `server.mjs:1550` (slot op het portaal), `server.mjs:1621` (grootte van de body), `server.mjs:1760-1764` (`klantRelay`), `server.mjs:2008-2014` (taak `declaratie-bundel`); `achtergrond.mjs:47` (soort van de taak); `app.js:240`, `app.js:246` (menu), `app.js:666-672`, `app.js:690`, `app.js:811`, `app.js:817`, `app.js:825-830` (Mijn uren), `app.js:1814-1870` (parkeerbon in het ritvenster), `app.js:1885-1955` (bonnen), `app.js:1986-1996`, `app.js:3172-3176` (opslag), `app.js:5094-5096`, `app.js:5223`, `app.js:5231`, `app.js:5283` (offline); `urenapp/urenapp.js:211-276`, `urenapp/urenapp.js:301-302`, `urenapp/urenapp.js:506`, `urenapp/urenapp.js:626`; `ritten/schermen.js:106-108`, `ritten/schermen.js:142`, `ritten/schermen.js:149-199`; `werk/scherm.js:3879`, `werk/scherm.js:3907-3931`.

Gelezen, helemaal: `declaraties.mjs`, `declaraties/bundel.mjs`, de migraties `019`, `025`, `028`, `1321`.

Gelezen, deels: `declaraties/toets.mjs` (regels 1-35 en de regels met `assert`); `server.mjs` (239, 250, 276, 316-322, 520-525, 953-954, 1258, 1325-1345, 1404, 1550, 1621, 1755-1765, 2004-2016 en wat zoeken op de namen van deze module opleverde); `app.js` (111-140, 240-246, 383-395, 562, 656-692, 805-830, 1814-1871, 1884-1996, 3168-3176, 5090-5100, 5218-5235, 5278-5285); `urenapp/urenapp.js` (205-310, 506, 626); `ritten/schermen.js` (100-200); `werk/scherm.js` (3879, 3900-3931); `toets.mjs` (2144-2234 en de regels met `declaraties` tot 2269); `hulp.mjs` (40-87); `uren.mjs` (36-45); `ritten.mjs` (46, 125-165); `payroll/payroll.mjs` (40-56); `push.mjs` (107); `facturen.mjs` (17, 244-248, 348-372 via zoeken); `reiskosten.mjs` (19, 149, 200-201 via zoeken); `amex/fleurmail.mjs` (8-17, 77 via zoeken); `achtergrond.mjs` (47); `sales/schermen.js` (38-55); `dzt-schil.js` (681-683); de migraties `1270` (1-12, 26-28), `1325` (1-9), `1350` (15-16), `1560` (13), `991` (5), `996` (4); `CLAUDE.md` (525-536, 728-736, 1755-1762, 3020-3060); `package.json` (18, 25); `bouwpoort.json` (18).

Niet gelezen: `docs/` (de treffers in `docs/` op "declarat" zijn niet geopend); de rest van `facturen.mjs`, `reiskosten.mjs`, `payroll/`, `amex/`, `ritten.mjs`: buiten de afbakening of alleen als koppeling genoemd. De afhandeling van `idempotency-key` in `server.mjs` is niet gelezen.

## Wie mag wat

De rij rol per recht komt uit de migraties; de stand in productie is `[onbekend]`.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `decl.eigen` (elke rol die bij migratie 019 `rit.eigen` had; ook techlead; niet stagiair) | Eigen bonnen lezen, inleveren, aanpassen, weghalen, het eigen bonbestand bekijken, een eigen parkeerbon aan een eigen rit koppelen | `declaraties.mjs:78`, `declaraties.mjs:83`, `declaraties.mjs:60`, `declaraties.mjs:153`; rollen: `migraties/019-declaraties.sql:29`, `migraties/1560-techlead-rechten.sql:13`, `migraties/996-urenapp.sql:4` |
| `rit.overzicht` | Bonnen van een ander lezen en hun bestand bekijken; de opslag lezen | `declaraties.mjs:78`, `declaraties.mjs:153`, `declaraties.mjs:143` |
| `factuur.lezen` | De opslag lezen | `declaraties.mjs:143` |
| `tarief.schrijven` | De opslag zetten | `declaraties.mjs:145` |
| `uur.goedkeuren` | Een bon van een ander in een goedgekeurde week corrigeren; nooit de eigen | `hulp.mjs:76`, `hulp.mjs:81` |
| Rechten die met `tarief.` of `factuur.` beginnen | Alleen het account met het e-mailadres van de eigenaar houdt ze | `server.mjs:322`, `server.mjs:524` |
| De eigenaar (`cc.eigenaar`, het vaste e-mailadres, niet het agent-account) | Bonnen: akkoord lezen; akkoord, afwijzen, ongedaan; voor ieder ander 404 | `declaraties/bundel.mjs:210` |
| Wie op de pc een commando mag draaien | De bundel aan of uit zetten, de adressen en de grens zetten | `declaraties/bundel.mjs:239-257` |
| De module Ritten en bonnen per persoon uit | Alle rechten die met `decl.` beginnen vallen weg | `hulp.mjs:47`, `hulp.mjs:59` |
| De host `uren.dztechnologies.dev` | Van deze module alleen `/api/declaraties`, `/api/declaraties/:id`, `/api/declaraties/:id/bon` en `/api/declaraties/:id/correctie`; niet `/rit`, `bonopslag`, `bonakkoord` | `server.mjs:239`, `server.mjs:1336` |
| De hosts van Werk (support en projecten) | Geen enkele route van deze module | `server.mjs:250`, `server.mjs:1339` |
| De host `portal.dztechnologies.dev` | Iedereen de routes uit `UREN_PAD`; de andere routes alleen de eigenaar | `server.mjs:276`, `server.mjs:1550` |

## Functionaliteiten

Eén bestand per functionaliteit in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| DEC-01 | Bonnen van een periode lezen | aan | [dec-01-bonnen-van-een-periode-lezen.md](functionaliteiten/dec-01-bonnen-van-een-periode-lezen.md) |
| DEC-02 | Een bon inleveren | aan | [dec-02-een-bon-inleveren.md](functionaliteiten/dec-02-een-bon-inleveren.md) |
| DEC-03 | Een bon aanpassen | aan | [dec-03-een-bon-aanpassen.md](functionaliteiten/dec-03-een-bon-aanpassen.md) |
| DEC-04 | Een bon weghalen | aan | [dec-04-een-bon-weghalen.md](functionaliteiten/dec-04-een-bon-weghalen.md) |
| DEC-05 | Het bonbestand bekijken | aan | [dec-05-het-bonbestand-bekijken.md](functionaliteiten/dec-05-het-bonbestand-bekijken.md) |
| DEC-06 | Een parkeerbon aan een rit koppelen | aan | [dec-06-een-parkeerbon-aan-een-rit-koppelen.md](functionaliteiten/dec-06-een-parkeerbon-aan-een-rit-koppelen.md) |
| DEC-07 | Een bon corrigeren na goedkeuring | aan | [dec-07-een-bon-corrigeren-na-goedkeuring.md](functionaliteiten/dec-07-een-bon-corrigeren-na-goedkeuring.md) |
| DEC-08 | Een concept uit een reis bevestigen | aan (concepten ontstaan alleen als de reiskostenautomaat aan staat) | [dec-08-een-concept-uit-een-reis-bevestigen.md](functionaliteiten/dec-08-een-concept-uit-een-reis-bevestigen.md) |
| DEC-09 | Een bon aan een Amex-afschrijving koppelen bij opslaan | aan (geen scherm) | [dec-09-amex-koppelen-bij-opslaan.md](functionaliteiten/dec-09-amex-koppelen-bij-opslaan.md) |
| DEC-10 | Bonnen in Mijn uren van Command | doorgestuurd op het portaal | [dec-10-bonnen-in-mijn-uren-van-command.md](functionaliteiten/dec-10-bonnen-in-mijn-uren-van-command.md) |
| DEC-11 | Bonnen offline in de wachtrij van Command | aan; scherm doorgestuurd op het portaal | [dec-11-bonnen-offline-in-de-wachtrij-van-command.md](functionaliteiten/dec-11-bonnen-offline-in-de-wachtrij-van-command.md) |
| DEC-12 | Bonnen in de Uren-app | aan | [dec-12-bonnen-in-de-uren-app.md](functionaliteiten/dec-12-bonnen-in-de-uren-app.md) |
| DEC-13 | Kosten toevoegen op de tab Reiskosten | aan (op het portaal) | [dec-13-kosten-toevoegen-op-de-tab-reiskosten.md](functionaliteiten/dec-13-kosten-toevoegen-op-de-tab-reiskosten.md) |
| DEC-14 | De opslag op doorbelaste bonnen | aan | [dec-14-de-opslag-op-doorbelaste-bonnen.md](functionaliteiten/dec-14-de-opslag-op-doorbelaste-bonnen.md) |
| DEC-15 | Door te belasten bonnen voor het factuurvoorstel | aan (geen scherm) | [dec-15-door-te-belasten-bonnen-voor-het-factuurvoorstel.md](functionaliteiten/dec-15-door-te-belasten-bonnen-voor-het-factuurvoorstel.md) |
| DEC-16 | Bonnen vanzelf beoordelen tot de grens per dag | aan (geen scherm) | [dec-16-bonnen-vanzelf-beoordelen.md](functionaliteiten/dec-16-bonnen-vanzelf-beoordelen.md) |
| DEC-17 | Opnieuw beoordelen na een wijziging | aan (geen scherm) | [dec-17-opnieuw-beoordelen-na-een-wijziging.md](functionaliteiten/dec-17-opnieuw-beoordelen-na-een-wijziging.md) |
| DEC-18 | Het blok Bonnen: akkoord | aan, alleen de eigenaar | [dec-18-het-blok-bonnen-akkoord.md](functionaliteiten/dec-18-het-blok-bonnen-akkoord.md) |
| DEC-19 | Akkoord geven, afwijzen of ongedaan maken | aan, alleen de eigenaar | [dec-19-akkoord-afwijzen-of-ongedaan.md](functionaliteiten/dec-19-akkoord-afwijzen-of-ongedaan.md) |
| DEC-20 | De dagmail aan de eigenaar | achter de schakelaar `declaratie_bundel.aan` (beginwaarde aan) | [dec-20-de-dagmail-aan-de-eigenaar.md](functionaliteiten/dec-20-de-dagmail-aan-de-eigenaar.md) |
| DEC-21 | De stand van de bundel per verloningsmaand | aan (geen scherm) | [dec-21-de-stand-van-de-bundel.md](functionaliteiten/dec-21-de-stand-van-de-bundel.md) |
| DEC-22 | De bundel vastleggen en versturen | achter de schakelaar `declaratie_bundel.aan` (beginwaarde aan); uit = schaduw | [dec-22-de-bundel-vastleggen-en-versturen.md](functionaliteiten/dec-22-de-bundel-vastleggen-en-versturen.md) |
| DEC-23 | De ronde elk uur | aan (taak) | [dec-23-de-ronde-elk-uur.md](functionaliteiten/dec-23-de-ronde-elk-uur.md) |
| DEC-24 | De bundel instellen met een commando | aan (alleen op de pc) | [dec-24-de-bundel-instellen-met-een-commando.md](functionaliteiten/dec-24-de-bundel-instellen-met-een-commando.md) |

Routes van de bestanden van deze module en waar ze staan:

| Route | Functionaliteit |
|---|---|
| `GET /api/declaraties` (`declaraties.mjs:74`) | DEC-01, DEC-10, DEC-12 |
| `POST /api/declaraties` (`declaraties.mjs:82`) | DEC-02, DEC-06 (met `rit_id`), DEC-09, DEC-13 |
| `PUT /api/declaraties/:id` (`declaraties.mjs:94`) | DEC-03, DEC-08, DEC-09 |
| `POST /api/declaraties/:id/rit` (`declaraties.mjs:113`) | DEC-06 |
| `DELETE /api/declaraties/:id` (`declaraties.mjs:121`) | DEC-04 |
| `POST /api/declaraties/:id/correctie` (`declaraties.mjs:129`) | DEC-07 |
| `GET /api/bonopslag` (`declaraties.mjs:143`) | DEC-14 |
| `PUT /api/bonopslag` (`declaraties.mjs:144`) | DEC-14 |
| `GET /api/declaraties/:id/bon` (`declaraties.mjs:151`) | DEC-05 |
| `GET /api/bonakkoord` (`declaraties/bundel.mjs:212`) | DEC-18 |
| `POST /api/bonakkoord/:id` (`declaraties/bundel.mjs:223`) | DEC-19 |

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
