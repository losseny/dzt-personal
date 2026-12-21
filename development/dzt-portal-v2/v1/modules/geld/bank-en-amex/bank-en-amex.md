# Module: Bank en AMEX

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module leest bankafschriften van ABN AMRO in (CAMT.053 of het tekstbestand), controleert per afschrift het saldo, herkent betalingen van facturen en deelt uitgaven per tegenpartij in categorieën in. Daarnaast houdt ze de AMEX-kaart bij per afschriftperiode: per regel zakelijk of privé, vanzelf ingedeeld met vaste regels, met voorstellen van een taalmodel voor de rest, een overzicht voor de boekhouder (download, Drive en een mail die vanzelf gaat) en de vergoeding van het zakelijke deel aan de eigenaar. De schermen staan in de schil Sales onder Geld: `/sales#geld` (Overzicht), `/sales#analyse` (Analyse) en `/sales#amex` (AMEX). Alles is in de praktijk alleen voor de eigenaar.

## Afbakening en bestanden

Erbij: het inlezen van bankafschriften, de saldocontrole, de herkenning van de AMEX-afrekening, betalingen herkennen en koppelen, categorieën en hun regels per tegenpartij, het geldinzicht (`GET /api/geld`), AMEX per periode (indelen, regels, voorstellen, overzicht, Drive, mail, vergoeding), de PDF-lezer van het AMEX-afschrift, de eigen Excel-schrijver en de schermen Geld, Analyse en AMEX.

Niet erbij (zie [koppelingen](koppelingen.md)): facturen zelf en het terugzetten naar niet betaald (Facturen), ritten, bonnen en het koppelen van een AMEX-regel aan een rit of bon (Ritten en reiskosten, Declaraties), de inkoopfacturen en de pain.001-schrijver (Inkoop), de reiskosten uit betaalbewijzen (Ritten en reiskosten), Financiën (Privé), de Drive-toestemming (Geheimen en koppelingen) en de agenda en urenvoorstellen (Uren, Kantoor).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `bank.mjs` | Bankimport (CAMT.053 en ABN-tekst), saldocontrole, AMEX-afrekening, betalingsvoorstellen en koppelen, `OPEN_CENT`, categorieën en `tegenpartij`, `GET /api/geld` | 343 |
| `amex/amex.mjs` | AMEX per periode: perioden, indelen, vaste regels (`deelIn`), voorstel van het model, overzicht, Drive, betaalbestand, vergoeding, instellingen | 532 |
| `amex/pdf.mjs` | Het AMEX-afschrift als PDF lezen | 107 |
| `amex/xlsx.mjs` | Een kaal Excel-bestand zonder extra pakket | 54 |
| `amex/fleurmail.mjs` | Het overzicht vanzelf per mail, met een opdrachtregel voor de schakelaar | 83 |
| `amex/toets.mjs` | Moduletoets van AMEX | 336 |
| `ritten.mjs` | `POST /api/amexinvoer` en `POST /api/amexkoppel`, `leesAmex`, `koppelAmex` (module Ritten en reiskosten) | 451 (deel) |
| `server.mjs` | Import en aanhaken van de routes, het slot Geld alleen voor de eigenaar, de lijst voor het portaal, de grootte van een verzoek, het model, de twee achtergrondtaken | 2411 (deel) |
| `sales/schermen.js` | De schermen Geld, Analyse en AMEX (module Offertes) | 2238 (deel) |
| `sales/sales.js` | De hashes `geld`, `amex`, `analyse` en de tab Geld | 185 (deel) |
| `app.js` | Doorsturen van `#geld` naar `/sales`, offline klaarzetten van `GET /api/geld` | 10624 (deel) |
| `dzt-schil.js` | Menu-item Geld | 1428 (deel) |
| `migraties/017-ritten-export-factuur-amex.sql` | `amex_import`, `amex_transactie`, `rit.amex_id`, recht `amex.import` | 63 |
| `migraties/021-bank-en-geld.sql` | `bank_import`, `bank_afschrift`, `bank_transactie`, rechten `geld.lezen` en `bank.import` | 54 |
| `migraties/022-geld-categorieen.sql` | `geld_categorie`, `geld_regel`, kolommen `categorie_id` | 20 |
| `migraties/941-financien.sql` | Formaat `abn_tab` in `bank_import` (regels 76-77) | 87 (deel) |
| `migraties/1291-amex-maand.sql` | Soort, bron, project, land, btw op `amex_transactie`; `geld_regel.amex_*`; `amex_vergoeding` | 30 |
| `migraties/1329-amex-voorstel.sql` | Bronnen `reis`, `agenda`, `eerder`; kolommen `voorstel_*` | 11 |
| `migraties/1330-amex-fleur-mail.sql` | `amex_fleur_mail` en de schakelaar | 17 |
| `migraties/1351-verbeterpunten-indexen-2.sql` | Twee indexen voor wat nog in te delen is (regels 16-17) | 19 (deel) |
| `toets.mjs` | Blok bankafschrift en geldfixes | 3108 (deel) |
| `financien/toets.mjs` | Het ABN-tekstbestand | 329 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:53`, `server.mjs:57-59`, `server.mjs:301-303`, `server.mjs:320-322`, `server.mjs:524`, `server.mjs:959-960`, `server.mjs:1621`, `server.mjs:1768`, `server.mjs:2015-2032`; `ritten.mjs:384-434`; `sales/schermen.js:989-1249`; `sales/sales.js:148`, `sales/sales.js:155`; `app.js:114-118`, `app.js:5289`; `dzt-schil.js:673`; `achtergrond.mjs:47`; `hulp.mjs:50`.

Gelezen, helemaal: `bank.mjs`, `amex/amex.mjs`, `amex/pdf.mjs`, `amex/xlsx.mjs`, `amex/fleurmail.mjs`, de migraties 017, 021, 022, 1291, 1329 en 1330.

Gelezen, deels: `amex/toets.mjs` (koppen van de blokken en de beweringen); `server.mjs` (53-59, 255-325, 1130-1140, 1404, 1621, 1768, 2005-2032 en de regels die zoeken op `amex`, `bank` en `geld` oplevert); `ritten.mjs` (95-141, 169, 375-440); `sales/schermen.js` (989-1253); `sales/sales.js` (148, 155); `app.js` (110-125, 5270-5292); `dzt-schil.js` (670-675); `hulp.mjs` (44-62); `achtergrond.mjs` (47); `toets.mjs` (546-550, 750-822, 2130-2142, 2889-2952 gericht); `financien/toets.mjs` (1-10, 50-52); `CLAUDE.md` (40, 460-516, 686-715, 3326-3340); `migraties/941-financien.sql` en `migraties/1351-verbeterpunten-indexen-2.sql` op de regels over bank en AMEX.

Niet gelezen: `drive.mjs`, `sleutel-drive-amex.mjs`, `inkoop/batch.mjs` en `inkoop/inkoop.mjs` (behalve de regels van de geïmporteerde functies), `kantoor/bronnen.mjs`, `uren.mjs`, `declaraties/bundel.mjs`, `mail/planblok.mjs`, `facturen.mjs` (behalve regel 605), `financien/`, `ritten/schermen.js` (behalve de twee aanroepen), `reiskosten.mjs`; het plan `amex-en-maandafsluiting-24nov.md` staat buiten de repo.

## Wie mag wat

De rol per recht komt uit de migraties. Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `geld.lezen` (admin, finance) | `GET /api/geld`, `GET /api/geldcategorieen`, `GET /api/geldindelen`, `GET /api/banktransacties`; de tabs Overzicht, AMEX en Analyse | `bank.mjs:214`; `sales/schermen.js:997`; rollen: `migraties/021-bank-en-geld.sql:53` |
| `bank.import` (admin, finance) | Een bankafschrift inlezen; uitgaven indelen per tegenpartij | `bank.mjs:218`, `bank.mjs:310`; rollen: `migraties/021-bank-en-geld.sql:53` |
| `factuur.betaling` | Een bijschrijving aan een factuur koppelen; bij de import sterke matches op betaald | `bank.mjs:338`, `bank.mjs:241` |
| Geld alleen voor de eigenaar | Rechten die beginnen met `geld.`, `bank.`, `factuur.` of `tarief.` vallen bij het inloggen weg voor elk account behalve dat van de eigenaar (`EIGENAAR`) | `server.mjs:320-322`, `server.mjs:524`, `server.mjs:316` |
| De eigenaar (geen agent, `cc.eigenaar` en het e-mailadres van de eigenaar) | Alle AMEX-routes; voor ieder ander geven ze 404. Inlezen en koppelen van AMEX in `ritten.mjs` met dezelfde controle (403) | `amex/amex.mjs:361`, `ritten.mjs:169`, `ritten.mjs:385` |
| `amex.import` (admin) | Geen route in de gelezen code vraagt dit recht | `migraties/017-ritten-export-factuur-amex.sql:63`, `migraties/1291-amex-maand.sql:30` |
| De module Geld en bank per persoon uit | Rechten die met `geld.` of `bank.` beginnen vallen voor die persoon weg | `hulp.mjs:50`, `hulp.mjs:59` |
| De host `portal.dztechnologies.dev` | De routes van deze module bestaan daar alleen voor de eigenaar (`PORTAAL_EIGENAAR_ROUTES`) | `server.mjs:301-303`, `server.mjs:1404` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`. BNK-01 tot en met BNK-13 gaan over de bank en het geldinzicht, BNK-14 tot en met BNK-30 over AMEX.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| BNK-01 | Een bankafschrift inlezen | aan | [bnk-01-een-bankafschrift-inlezen.md](functionaliteiten/bnk-01-een-bankafschrift-inlezen.md) |
| BNK-02 | De AMEX-afrekening op de bank herkennen | aan | [bnk-02-de-amex-afrekening-op-de-bank-herkennen.md](functionaliteiten/bnk-02-de-amex-afrekening-op-de-bank-herkennen.md) |
| BNK-03 | Betalingen herkennen: voorstellen bij bijschrijvingen | aan | [bnk-03-betalingen-herkennen.md](functionaliteiten/bnk-03-betalingen-herkennen.md) |
| BNK-04 | Een bijschrijving aan een factuur koppelen | aan | [bnk-04-een-bijschrijving-aan-een-factuur-koppelen.md](functionaliteiten/bnk-04-een-bijschrijving-aan-een-factuur-koppelen.md) |
| BNK-05 | Een sterke match vanzelf op betaald bij de import | aan, met `factuur.betaling` | [bnk-05-een-sterke-match-vanzelf-op-betaald.md](functionaliteiten/bnk-05-een-sterke-match-vanzelf-op-betaald.md) |
| BNK-06 | Banktransacties van een periode lezen | aan; geen scherm | [bnk-06-banktransacties-van-een-periode-lezen.md](functionaliteiten/bnk-06-banktransacties-van-een-periode-lezen.md) |
| BNK-07 | Geldinzicht lezen | aan | [bnk-07-geldinzicht-lezen.md](functionaliteiten/bnk-07-geldinzicht-lezen.md) |
| BNK-08 | Categorieën lezen | aan | [bnk-08-categorieen-lezen.md](functionaliteiten/bnk-08-categorieen-lezen.md) |
| BNK-09 | Uitgaven indelen per tegenpartij | aan | [bnk-09-uitgaven-indelen-per-tegenpartij.md](functionaliteiten/bnk-09-uitgaven-indelen-per-tegenpartij.md) |
| BNK-10 | Onthouden categorieën vanzelf toepassen | aan; geen scherm | [bnk-10-onthouden-categorieen-vanzelf-toepassen.md](functionaliteiten/bnk-10-onthouden-categorieen-vanzelf-toepassen.md) |
| BNK-11 | Het scherm Geld (Overzicht) | aan | [bnk-11-het-scherm-geld-overzicht.md](functionaliteiten/bnk-11-het-scherm-geld-overzicht.md) |
| BNK-12 | Het scherm Analyse | aan | [bnk-12-het-scherm-analyse.md](functionaliteiten/bnk-12-het-scherm-analyse.md) |
| BNK-13 | Het open bedrag van een factuur (`OPEN_CENT`) | aan; geen scherm | [bnk-13-het-open-bedrag-van-een-factuur.md](functionaliteiten/bnk-13-het-open-bedrag-van-een-factuur.md) |
| BNK-14 | Een AMEX-afschrift inlezen (CSV of PDF) | aan | [bnk-14-een-amex-afschrift-inlezen.md](functionaliteiten/bnk-14-een-amex-afschrift-inlezen.md) |
| BNK-15 | Het AMEX-afschrift als PDF lezen | aan | [bnk-15-het-amex-afschrift-als-pdf-lezen.md](functionaliteiten/bnk-15-het-amex-afschrift-als-pdf-lezen.md) |
| BNK-16 | De afschriftperiode en de begindag | aan | [bnk-16-de-afschriftperiode-en-de-begindag.md](functionaliteiten/bnk-16-de-afschriftperiode-en-de-begindag.md) |
| BNK-17 | Een AMEX-periode bekijken | aan | [bnk-17-een-amex-periode-bekijken.md](functionaliteiten/bnk-17-een-amex-periode-bekijken.md) |
| BNK-18 | Alle AMEX-perioden op een rij | aan | [bnk-18-alle-amex-perioden-op-een-rij.md](functionaliteiten/bnk-18-alle-amex-perioden-op-een-rij.md) |
| BNK-19 | Een AMEX-regel indelen | aan | [bnk-19-een-amex-regel-indelen.md](functionaliteiten/bnk-19-een-amex-regel-indelen.md) |
| BNK-20 | AMEX-regels vanzelf indelen | aan; geen scherm | [bnk-20-amex-regels-vanzelf-indelen.md](functionaliteiten/bnk-20-amex-regels-vanzelf-indelen.md) |
| BNK-21 | Een voorstel van het model voor open AMEX-regels | aan als er een model is | [bnk-21-een-voorstel-van-het-model.md](functionaliteiten/bnk-21-een-voorstel-van-het-model.md) |
| BNK-22 | Nee op een voorstel | aan | [bnk-22-nee-op-een-voorstel.md](functionaliteiten/bnk-22-nee-op-een-voorstel.md) |
| BNK-23 | De automaat AMEX-voorstel | aan; geen scherm | [bnk-23-de-automaat-amex-voorstel.md](functionaliteiten/bnk-23-de-automaat-amex-voorstel.md) |
| BNK-24 | Het overzicht voor de boekhouder downloaden | aan | [bnk-24-het-overzicht-voor-de-boekhouder-downloaden.md](functionaliteiten/bnk-24-het-overzicht-voor-de-boekhouder-downloaden.md) |
| BNK-25 | Het overzicht in de map op Drive zetten | aan, met Drive-toestemming | [bnk-25-het-overzicht-in-de-map-op-drive-zetten.md](functionaliteiten/bnk-25-het-overzicht-in-de-map-op-drive-zetten.md) |
| BNK-26 | Het overzicht vanzelf per mail aan de boekhouder | instelling `amex_fleur_mail` (aan); uit is schaduw | [bnk-26-het-overzicht-vanzelf-per-mail.md](functionaliteiten/bnk-26-het-overzicht-vanzelf-per-mail.md) |
| BNK-27 | De eigen rekening voor de vergoeding | aan | [bnk-27-de-eigen-rekening-voor-de-vergoeding.md](functionaliteiten/bnk-27-de-eigen-rekening-voor-de-vergoeding.md) |
| BNK-28 | Het betaalbestand voor de vergoeding | aan | [bnk-28-het-betaalbestand-voor-de-vergoeding.md](functionaliteiten/bnk-28-het-betaalbestand-voor-de-vergoeding.md) |
| BNK-29 | Een periode op vergoed zetten of terughalen | aan | [bnk-29-een-periode-op-vergoed-zetten.md](functionaliteiten/bnk-29-een-periode-op-vergoed-zetten.md) |
| BNK-30 | Het scherm AMEX | aan | [bnk-30-het-scherm-amex.md](functionaliteiten/bnk-30-het-scherm-amex.md) |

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
