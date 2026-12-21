# Module: Facturen

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module Facturen maakt van goedgekeurde uren, ritten en bonnen, van vrije regels, van een offerte met akkoord of van een PO een conceptfactuur, laat die bewerken en geeft hem uit met een nummer dat doorloopt op de Harvest-reeks, een vaste kopie en een PDF in huisstijl. Daarna volgen creditnota, betaling, de stand bij Exact, een mailconcept in Gmail met controle op verzenden en een CSV voor de boekhouding. Het scherm Facturen staat in Command op `#facturen` (menu Uren en geld, `app.js:559`) en op het portaal op `/sales#facturen` onder Geld, alleen voor de eigenaar (`sales/sales.js:148`, `dzt-schil.js:673`). `geld.mjs` levert de rekenregels voor geld in hele centen voor het hele portaal; `factuur_pdf.mjs` levert de PDF-motor die ook andere modules gebruiken.

## Afbakening en bestanden

Erbij: het urenvoorstel, vrije facturen, de route voor termijnfacturen, factuurvoorstellen uit een PO (lezen, Ja, Nee), de lijst met waarschuwingen, het Harvest-archief lezen en betaald zetten, bewerken, klantgegevens vanaf de factuur, annuleren, uitgeven, PDF, pro forma, creditnota, overdracht, betaling, mailconcept, mailcontrole, export, bedrijfsgegevens, de lezers voor de ochtendbriefing en Kantoor, de PDF-motor en geld als eenheid.

Niet erbij (zie [koppelingen](koppelingen.md)): het maken van termijnfacturen zelf (Offertes, `termijnen.mjs`), Care-facturen en meerwerk (Care), het ontstaan van een PO-voorstel (Orders en PO), de bankimport en `OPEN_CENT` (Bank en Amex), de verzending naar Exact (`inkoop/exact.mjs`, Inkoop), de Harvest-import (`harvest.mjs`), het versturen van een concept (Mail), de factuurtools voor Claude (`urenmcp/`), het scherm Geld en zijn andere tabs.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `facturen.mjs` | Alle 25 routes van de module, de taakfunctie `controleerFactuurMails`, `harvestBetaling`, de waarschuwingen in SQL, `weergaveRegels`, `totalen`, `ibanGeldig` en drie lezers voor andere modules | 714 |
| `factuur_pdf.mjs` | De HTML van de factuur in twee talen en de PDF met Chrome; `maakPdf`, `ASSETS` en `POPPINS` voor andere modules | 150 |
| `geld.mjs` | Geld in hele centen: invoer, weergave, optellen, afronden, btw; zelftoets | 92 |
| `server.mjs` | Import en aansluiting van de routes, de lezer `harvest`, `naUitgeven`, `GELD_RECHT`, de lijst voor de eigenaar op het portaal, de taak `factuurmail`, de foutvertaling bij een dubbele reservering, de PDF naar de browser | 2411 (deel) |
| `sales/schermen.js` | De schermen Facturen en Factuur en hun vensters (bestand van de module Offertes) | 2238 (deel) |
| `app.js` | Scherm en menu in Command, doorsturen naar het portaal, Bedrijfsgegevens onder Instellingen, de cache voor offline | 10624 (deel) |
| `scripts/harvest-betaald.mjs` | Een Harvest-factuur op betaald zetten vanaf de pc | 24 |
| `migraties/011-facturen.sql` | `factuur`, `factuur_regel`, `factuur_teller`, `instelling`, de triggers, de rechten | 110 |
| `migraties/015-factuur-mail-betaling.sql` | Betaling, offerte, `factuur_mail`, `factuur.betaling` | 48 |
| Overige migraties | `017` (rit), `023` (Care), `025` (bon), `026` (taal), `1013` (termijn), `1284` (juridische naam), `1315` (`factuur_exact`), `1317` en `1318` (`harvest_factuur`), `1334` (factuurmail), `1338` (PO-voorstel), `1339` (reden annuleren), `1350` (index), `1375` (Harvest betaald, `betaald_gezet`), `1505` (`mcp.factuur`) | zie [gegevens](gegevens.md) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:38` (import), `server.mjs:297-299` (routes voor de eigenaar op het portaal), `server.mjs:320-322` en `server.mjs:524` (`GELD_RECHT`), `server.mjs:927` (aansluiting), `server.mjs:1640-1648` (bestand en foutvertaling), `server.mjs:1757` en `server.mjs:1765` (lezer en back-up), `server.mjs:2358-2362` (taak `factuurmail`); `app.js:114-142` (doorsturen), `app.js:368`, `app.js:559`, `app.js:2569-2586`, `app.js:5288`, `app.js:5309-5313`; `sales/schermen.js:1251-1562`, `sales/schermen.js:1893-2177`; `sales/sales.js:148`, `sales/sales.js:155`; `dzt-schil.js:673`, `dzt-schil.js:695`.

Gelezen, helemaal: `facturen.mjs`, `factuur_pdf.mjs`, `geld.mjs`, `scripts/harvest-betaald.mjs`, `migraties/011-facturen.sql`, `migraties/015-factuur-mail-betaling.sql`, `migraties/1284-juridische-naam.sql`, `migraties/1317-harvest-facturen.sql`, `migraties/1338-po-factuurvoorstel.sql`, `migraties/1339-factuur-annuleer-reden.sql`, `migraties/1375-harvest-betaald-portaal.sql`, `migraties/1505-mcp-factuur.sql`, `docs/module-6-facturen-opdracht.md`.

Gelezen, deels: `server.mjs` (255-335, 515-530, 622-633, 1252-1260, 1342, 1404, 1528-1552, 1640-1650, 1750-1770, 1970-1990, 2348-2365 en de regels die zoeken op `factuur` oplevert); `sales/schermen.js` (1-55 koppen, 905-925, 989-1100, 1251-1565, 1890-2190); `app.js` (105-160, 368, 555-562, 2560-2595, 5096, 5280-5315); `CLAUDE.md` (30-45, 176-184, 280-330, 478-486, 1128-1140); `urenmcp/mcp.mjs` (605-655, 1462-1482); `toets.mjs` (kopregels 540-1000, 2889-2960 en de regels op de routes); `backup.mjs` (236-250); `inkoop/exact.mjs` (regels op `factuur`); de overige migraties op de regels over facturen.

Niet gelezen: `termijnen.mjs`, `care.mjs`, `po/po.mjs`, `harvest.mjs`, `gmail.mjs`, `mail/verstuur.mjs`, `bank.mjs` (behalve `OPEN_CENT`), `ritten.mjs` en `declaraties.mjs` (behalve de geïmporteerde functies), `sales/toets.mjs`, `kantoor/toets.mjs`: ze horen bij andere modules en staan alleen als koppeling genoemd.

Alle onderwerpen van het sjabloon hebben een bestand; [offline-en-toestellen](offline-en-toestellen.md) is kort, omdat factuurroutes niet in de wachtrij staan.

## Wie mag wat

De rol per recht komt uit de migraties; daarna houdt alleen het account van de eigenaar de rechten die met `factuur.` beginnen. Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `factuur.lezen` (admin, finance) | Te factureren, open uren, de lijst, Harvest-facturen, een factuur, PO-voorstellen lezen, PDF, pro forma, mailcontrole, export, bedrijfsgegevens lezen | `facturen.mjs:199`, `facturen.mjs:227`, `facturen.mjs:254`, `facturen.mjs:261`, `facturen.mjs:282`, `facturen.mjs:303`, `facturen.mjs:444`, `facturen.mjs:209`, `facturen.mjs:644`, `facturen.mjs:651`, `facturen.mjs:665`; rollen `migraties/011-facturen.sql:100` |
| `factuur.schrijven` (admin) | Concept maken, bewerken, klantgegevens, PO-voorstel Ja en Nee, annuleren, creditnota, mailconcept, pro forma in Gmail | `facturen.mjs:200`, `facturen.mjs:328`, `facturen.mjs:382`, `facturen.mjs:401`, `facturen.mjs:450`, `facturen.mjs:472`, `facturen.mjs:483`, `facturen.mjs:559`, `facturen.mjs:612`, `facturen.mjs:634`; rollen `migraties/011-facturen.sql:101` |
| `factuur.uitgeven` (admin) | Uitgeven | `facturen.mjs:499`; `migraties/011-facturen.sql:101` |
| `factuur.overdracht` (admin, finance) | De stand bij Exact zetten | `facturen.mjs:580`; `migraties/011-facturen.sql:102` |
| `factuur.betaling` (admin, finance) | Betaald zetten, ook een Harvest-factuur | `facturen.mjs:595`, `facturen.mjs:66`; `migraties/015-factuur-mail-betaling.sql:48` |
| `beheer.bedrijf` (admin, techlead) | Bedrijfsgegevens lezen en schrijven | `facturen.mjs:665`, `facturen.mjs:669`; `migraties/011-facturen.sql:103`, `migraties/1560-techlead-rechten.sql:10` |
| Alleen de eigenaar | Alle rechten `factuur.*` vallen bij het inloggen weg voor elk ander account | `server.mjs:320-322`, `server.mjs:524` |
| Het portaal | De factuurroutes alleen voor de eigenaar, met het tweede slot; geen bedrijfsgegevens | `server.mjs:297-299`, `server.mjs:279`, `server.mjs:1550`, `server.mjs:1530-1538` |
| `sales.dztechnologies.dev` | Geen factuurroutes (404) | `server.mjs:256`, `server.mjs:1342` |
| Gmail gekoppeld | Mailconcept en pro forma in Gmail alleen met de eigen gekoppelde Gmail | `facturen.mjs:613`, `facturen.mjs:635` |
| Claude (vlag `mcp.factuur`) | Alleen de eigenaar: concept met vrije regels, pro forma, concepten lezen | `urenmcp/mcp.mjs:71`, `migraties/1505-mcp-factuur.sql:1-4` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| FAC-01 | Te factureren per project | aan | [fac-01-te-factureren-per-project.md](functionaliteiten/fac-01-te-factureren-per-project.md) |
| FAC-02 | Open uren van een project | aan; geen scherm gevonden | [fac-02-open-uren-van-een-project.md](functionaliteiten/fac-02-open-uren-van-een-project.md) |
| FAC-03 | Concept uit goedgekeurde uren van een project | aan | [fac-03-concept-uit-goedgekeurde-uren.md](functionaliteiten/fac-03-concept-uit-goedgekeurde-uren.md) |
| FAC-04 | Vrije factuur (vaste prijs of termijn) | aan | [fac-04-vrije-factuur.md](functionaliteiten/fac-04-vrije-factuur.md) |
| FAC-05 | Termijnfacturen uit een offerte met akkoord | aan | [fac-05-termijnfacturen-uit-een-offerte.md](functionaliteiten/fac-05-termijnfacturen-uit-een-offerte.md) |
| FAC-06 | Factuurvoorstel uit een PO: lezen, Ja en Nee | aan | [fac-06-factuurvoorstel-uit-een-po.md](functionaliteiten/fac-06-factuurvoorstel-uit-een-po.md) |
| FAC-07 | De lijst van facturen met waarschuwingen | aan | [fac-07-de-lijst-van-facturen-met-waarschuwingen.md](functionaliteiten/fac-07-de-lijst-van-facturen-met-waarschuwingen.md) |
| FAC-08 | Harvest-facturen naast die van het portaal | aan | [fac-08-harvest-facturen-ernaast.md](functionaliteiten/fac-08-harvest-facturen-ernaast.md) |
| FAC-09 | Het overzicht Facturen | aan; in Command doorgestuurd voor de eigenaar | [fac-09-het-overzicht-facturen.md](functionaliteiten/fac-09-het-overzicht-facturen.md) |
| FAC-10 | Een factuur openen | aan | [fac-10-een-factuur-openen.md](functionaliteiten/fac-10-een-factuur-openen.md) |
| FAC-11 | Een concept bewerken | aan | [fac-11-een-concept-bewerken.md](functionaliteiten/fac-11-een-concept-bewerken.md) |
| FAC-12 | Klantgegevens vanaf de factuur | aan | [fac-12-klantgegevens-vanaf-de-factuur.md](functionaliteiten/fac-12-klantgegevens-vanaf-de-factuur.md) |
| FAC-13 | Een concept annuleren met een reden | aan | [fac-13-een-concept-annuleren.md](functionaliteiten/fac-13-een-concept-annuleren.md) |
| FAC-14 | Een factuur uitgeven | aan; back-up alleen zonder `UREN_PG` | [fac-14-een-factuur-uitgeven.md](functionaliteiten/fac-14-een-factuur-uitgeven.md) |
| FAC-15 | De PDF en het voorbeeld van een concept | aan | [fac-15-de-pdf-en-het-voorbeeld.md](functionaliteiten/fac-15-de-pdf-en-het-voorbeeld.md) |
| FAC-16 | Pro forma van een concept | aan | [fac-16-pro-forma.md](functionaliteiten/fac-16-pro-forma.md) |
| FAC-17 | De factuur-PDF maken (en de PDF-motor) | aan | [fac-17-de-factuur-pdf-maken.md](functionaliteiten/fac-17-de-factuur-pdf-maken.md) |
| FAC-18 | Creditnota | aan | [fac-18-creditnota.md](functionaliteiten/fac-18-creditnota.md) |
| FAC-19 | De stand bij Exact bijhouden | aan | [fac-19-stand-bij-exact-bijhouden.md](functionaliteiten/fac-19-stand-bij-exact-bijhouden.md) |
| FAC-20 | Een factuur op betaald zetten | aan | [fac-20-een-factuur-op-betaald-zetten.md](functionaliteiten/fac-20-een-factuur-op-betaald-zetten.md) |
| FAC-21 | Een Harvest-factuur op betaald zetten | aan | [fac-21-een-harvest-factuur-op-betaald-zetten.md](functionaliteiten/fac-21-een-harvest-factuur-op-betaald-zetten.md) |
| FAC-22 | Een factuur als concept in Gmail zetten | aan; vraagt een gekoppelde Gmail | [fac-22-factuur-als-concept-in-gmail.md](functionaliteiten/fac-22-factuur-als-concept-in-gmail.md) |
| FAC-23 | Een pro forma als concept in Gmail zetten | aan; vraagt een gekoppelde Gmail | [fac-23-pro-forma-als-concept-in-gmail.md](functionaliteiten/fac-23-pro-forma-als-concept-in-gmail.md) |
| FAC-24 | Versturen vanuit de factuur | aan; hangt af van de stand van versturen in de module Mail | [fac-24-versturen-vanuit-de-factuur.md](functionaliteiten/fac-24-versturen-vanuit-de-factuur.md) |
| FAC-25 | De mailcontrole: is de factuur verstuurd? | aan; taak alleen zonder `UREN_PG` | [fac-25-de-mailcontrole.md](functionaliteiten/fac-25-de-mailcontrole.md) |
| FAC-26 | Export voor de boekhouding (CSV) | aan | [fac-26-export-voor-de-boekhouding.md](functionaliteiten/fac-26-export-voor-de-boekhouding.md) |
| FAC-27 | Bedrijfsgegevens voor de factuur | aan | [fac-27-bedrijfsgegevens-voor-de-factuur.md](functionaliteiten/fac-27-bedrijfsgegevens-voor-de-factuur.md) |
| FAC-28 | Lezers voor de ochtendbriefing en Kantoor | aan | [fac-28-lezers-voor-ochtendbriefing-en-kantoor.md](functionaliteiten/fac-28-lezers-voor-ochtendbriefing-en-kantoor.md) |
| FAC-29 | Geld als eenheid: hele centen | aan | [fac-29-geld-als-eenheid.md](functionaliteiten/fac-29-geld-als-eenheid.md) |

Alle 25 routes uit `facturen.mjs` staan bij een functionaliteit: `GET /api/factureerbaar` (FAC-01), `GET /api/factureerbaar/:id` (FAC-02), `GET /api/facturen` (FAC-07), `GET /api/facturenharvest` (FAC-08), `GET /api/facturen/:id` (FAC-10), `POST /api/facturen` (FAC-03, FAC-04, FAC-05), `PUT /api/facturen/:id/klant` (FAC-12), `PUT /api/facturen/:id` (FAC-11), `GET /api/povoorstellen`, `POST /api/povoorstellen/:id/ja`, `POST /api/povoorstellen/:id/nee` (FAC-06), `POST /api/facturen/:id/annuleer` (FAC-13), `POST /api/facturen/:id/uitgeven` (FAC-14, FAC-18), `GET /api/facturen/:id/pdf` (FAC-15), `GET /api/facturen/:id/proforma` (FAC-16), `POST /api/facturen/:id/credit` (FAC-18), `POST /api/facturen/:id/overdracht` (FAC-19), `POST /api/harvestbetaling` (FAC-21), `POST /api/facturen/:id/betaling` (FAC-20), `POST /api/facturen/:id/mailconcept` (FAC-22), `POST /api/facturen/:id/proformaconcept` (FAC-23), `POST /api/facturen/:id/mailcontrole` (FAC-25), `GET /api/factuurexport` (FAC-26), `GET /api/instellingen` en `PUT /api/instellingen` (FAC-27). `factuur_pdf.mjs` en `geld.mjs` hebben geen routes.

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
| `scripts/harvest-betaald.mjs` | `uitrol-en-bewaking` | 1 | 1 |
