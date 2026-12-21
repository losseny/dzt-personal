# Module: Project-uitvoering

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap.
Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Project-uitvoering is wat er rond de uitvoering van een project gebeurt, naast de projectpagina zelf: de voortgang per item (uit een Google Sheet of uit de plekken in Documentatie) met een dagelijkse status-PDF, de scope en levering uit een mastersheet, de oplevering met aftekenlijst, handtekening en online akkoord van de klant, pakbonnen, de lijst Onderweg met het afvinken van binnengekomen pakketten en de Milestone-licenties met Care Plus. De schermen zijn vakken en knoppen op de projectpagina van Werk (`werk/scherm.js`), drie eigen pagina's (`/oplevering`, `/pakbon`, `/onderweg`), een publieke pagina voor de klant (`/oplevering-akkoord` op het adres van Mijn DZT) en de tab Licenties op `/sales`. Daarnaast draaien drie achtergrondtaken (`voortgang`, `ontvangst-push`, `licentie`) en twee herkenningen in de mailstroom (verzendmail, Care-melding). Alles is een regel, geen AI (commentaar `voortgang/routes.mjs:2`, `scope/scope.mjs:5`, `oplevering/oplevering.mjs:6`, `pakbon/pakbon.mjs:5`, `ontvangst/ontvangst.mjs:4`, `licentie/licentie.mjs:4`).

## Afbakening en bestanden

Erbij: alles in `voortgang/`, `scope/`, `oplevering/`, `pakbon/`, `ontvangst/` en `licentie/`; de delen van gedeelde bestanden die deze code aanroepen of tonen.

Niet erbij (zie [koppelingen](koppelingen.md)): de projectpagina en het projectlog (Projecten), de plekken en de documentatielaag `werk/projectdoc-rapport.mjs` (Project-documenten), de inkoopregels en hun orderstatus (`orders/`), Mijn DZT (Klantportaal), DZT Mail en de conceptmails, DZT Regels (Open), de inbox en push, de relay voor mail, Drive en Gmail.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `voortgang/voortgang.mjs` | Puur: de sheet lezen, tellen, de status als HTML, de vaste mailtekst, het Drive-id | 129 |
| `voortgang/routes.mjs` | Routes van Voortgang, de items uit Documentatie of de sheet, samenvoegen, de status, de dagronde | 254 |
| `scope/scope.mjs` | Mastersheet lezen, de scope rekenen, het verslag, de import op de opdrachtregel, de leesroute | 201 |
| `oplevering/oplevering.mjs` | De punten, de stand, de handtekening, het opleverrapport, de routes, het mailvoorstel, Mijn DZT | 405 |
| `oplevering/scherm.js` | De opleverpagina `/oplevering#<project>` | 209 |
| `oplevering/oplevering.html` | De pagina van de oplevering | 41 |
| `oplevering/akkoord.mjs` | Online akkoord: uitnodigen, code, sessie, akkoord, de mails | 222 |
| `oplevering/akkoord.js` | De publieke pagina van het akkoord | 82 |
| `oplevering/akkoord.html` | De pagina `/oplevering-akkoord` | 28 |
| `pakbon/pakbon.mjs` | Voorstel, keuring, HTML en de routes van pakbonnen | 184 |
| `pakbon/scherm.js` | De pagina `/pakbon` en `/pakbon#<project>` | 88 |
| `pakbon/pakbon.html` | De pagina van de pakbon | 27 |
| `ontvangst/ontvangst.mjs` | Onderweg en Binnen: routes, de verzendmail, de push | 252 |
| `ontvangst/scherm.js` | De pagina `/onderweg` | 104 |
| `ontvangst/onderweg.html` | De pagina van Onderweg | 29 |
| `licentie/licentie.mjs` | Parsers, koppelen, de rondes, het overzicht, de herinnering, de afloopmail, de Care-melding, de droogloop | 483 |
| `voortgang/toets.mjs`, `scope/toets.mjs`, `oplevering/toets.mjs`, `pakbon/toets.mjs`, `ontvangst/toets.mjs`, `licentie/toets.mjs` | Moduletoetsen | 251, 60, 348, 132, 161, 258 |
| `server.mjs` | Imports, de routes inhaken, de sloten per host, STATISCH, de publieke akkoordroutes en drie taken | 2411 (deel) |
| `werk/scherm.js` | Knoppen Oplevering en Pakbon, vakken Voortgang, Scope, Licenties, de knop Rapport (PDF) | 5067 (deel) |
| `sales/sales.js` | De tab Licenties op `/sales` | 185 (deel) |
| `scripts/oplevering.mjs` | De schakelaar van de oplevering per project | 21 |
| `scripts/licentie-import.mjs` | Eenmalige import van licenties uit een plan | 79 |
| Migraties | `1229`, `1241`, `1260`, `1261`, `1289`, `1290`, `1301`, `1313`, `1316`, `1328`, `1331` (deel), `1337`, `1352` (deel), `1391`, `1430` (deel), `1470`, `1490`, `1495`, `1500` | zie [gegevens](gegevens.md) |

Routes, taken en schermen van deze module in gedeelde bestanden: imports `server.mjs:49`, `server.mjs:137-143`, `server.mjs:174`; routes inhaken `server.mjs:942`, `server.mjs:956`, `server.mjs:967-973`, `server.mjs:485`; sloten `server.mjs:250-251`, `server.mjs:276-277`, `server.mjs:292`, `server.mjs:1339`; pagina's in STATISCH `server.mjs:1225-1227`; publieke pagina en routes van het akkoord `server.mjs:1374-1377`, `server.mjs:1390-1397`; grootte van een verzoek `server.mjs:1621`; taken `server.mjs:2002-2006`, `server.mjs:2103-2106`, `server.mjs:2374-2384`; schermen `werk/scherm.js:2208-2209`, `werk/scherm.js:2225`, `werk/scherm.js:2247`, `werk/scherm.js:2382`, `werk/scherm.js:2388`, `werk/scherm.js:3678-3800`, `werk/scherm.js:4419-4430`, `sales/sales.js:102-147`, `sales/sales.js:155`; tegel `portaal/portaal.js:268`, `portaal/portaal.js:328`.

Gelezen, helemaal: alle niet-toetsbestanden in de zes mappen, `scripts/oplevering.mjs`, `scripts/licentie-import.mjs`, de migraties `1229`, `1241`, `1260`, `1261`, `1289`, `1290`, `1301`, `1313`, `1316`, `1328`, `1337`, `1391`, `1470` (regels 1-36), `1495`, `1500`.

Gelezen, deels: `server.mjs` (de regels hierboven en wat zoeken op de namen van de module opleverde); `werk/scherm.js` (2208-2247, 2382-2388, 3676-3800, 4419-4430); `sales/sales.js` (100-155); `klantportaal/routes.mjs` (360-372); `mail/acties.mjs` (340-350); `regels/kern.mjs` (85-125, 140-146); `orders/inkoopstatus.mjs` (22, 49-53); `werk/projecten.mjs` (421-422, 443); `achtergrond.mjs` (38-47); `migraties/1222-mijn-gesprek.sql` (19-23); `migraties/1331-project-auto.sql` (29-74); `migraties/1430-klantstand-en-zicht.sql` (1-20); `migraties/1352-verbeterpunten-migraties-3.sql` (8-9); de toetsbestanden (de kopregels van de blokken); `CLAUDE.md` (3199-3245, 3264-3288, 3341-3354, 3450-3488, 3797-3820).

Niet gelezen: `werk/projectdoc-rapport.mjs`, `werk/projectdoc.mjs` (`installatieVan`), `werk/engineering.mjs` (`leesXlsx`), `orders/inkooptaken.mjs` (`inkoopArtikelen`), `po/po.mjs` (`leesQuote`, `pdfTekst`), `mail/concepten.mjs`, `klantportaal/klantmail.mjs`, `klantportaal/scherm.js`, `werk/support.mjs` en `werk/spiegel.mjs` buiten de aanroep, `push.mjs`, `drive.mjs`, `gmail.mjs`: buiten de afbakening, alleen als koppeling genoemd.

## Wie mag wat

Welke rollen een recht in productie hebben, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Het team (`werk.gebruiken`, geen agent, vlag `werk` aan) | Oplevering lezen, invullen, tekenen; pakbonnen lezen, PDF openen, een getekende pakbon één keer uploaden; Onderweg met klant en project, losse pakketten koppelen en weghalen | `oplevering/oplevering.mjs:214`, `pakbon/pakbon.mjs:90`, `pakbon/pakbon.mjs:150`, `ontvangst/ontvangst.mjs:114-117`, `ontvangst/ontvangst.mjs:205`, `ontvangst/ontvangst.mjs:215` |
| Het team voor Voortgang (`werk.gebruiken`, geen agent, stagiair, partner of klant, vlag `voortgang` aan) | Voortgang lezen | `voortgang/routes.mjs:144` |
| Het team voor Scope (`werk.gebruiken`, geen stagiair of partner) | Scope en levering lezen | `scope/scope.mjs:171` |
| De projectleider (`project.leider_id`) | Voortgang instellen, bijwerken, status maken | `voortgang/routes.mjs:146-147` |
| De eigenaar (`cc.eigenaar` en e-mail gelijk aan `EIGENAAR`, geen agent) | Alles van het team; ook Voortgang beheren, de oplevering afronden zonder handtekening, heropenen en uitnodigen voor het online akkoord, een pakbon maken en een getekende pakbon vervangen, Ongedaan bij Binnen van een ander, het licentieoverzicht en de hand-invoer | `voortgang/routes.mjs:143`, `oplevering/oplevering.mjs:208`, `oplevering/akkoord.mjs:59`, `pakbon/pakbon.mjs:89`, `ontvangst/ontvangst.mjs:112`, `licentie/licentie.mjs:348` |
| Een stagiair (`werk.eigen`) | Onderweg zonder klant, project of losse pakketten; Binnen op een inkoopregel; Ongedaan van wat hij zelf afvinkte; de foto openen | `ontvangst/ontvangst.mjs:113-116`, `ontvangst/ontvangst.mjs:148`, `ontvangst/ontvangst.mjs:180`, `ontvangst/ontvangst.mjs:195` |
| Wie afvinkte | Ongedaan binnen 7 dagen | `ontvangst/ontvangst.mjs:195-196` |
| Een partner van het project | Alleen het installatierapport via `GET /api/projectdocrapport/:id`; geen knop Pakbon | `oplevering/oplevering.mjs:322-329`, `werk/scherm.js:2209` |
| De ontvanger van een uitnodiging (geen account) | Op het adres van Mijn DZT een code vragen, binnenkomen, het rapport lezen en akkoord geven | `server.mjs:1374-1377`, `server.mjs:1390-1397`, `oplevering/akkoord.mjs:142-219` |
| De hosts `support.` en `projecten.` | Alleen paden in `WERK_PAD` en `WERK_SCHIL`; daarin staan `voortgang`, `projectscope`, `oplevering`, `ontvangst`, `ontvangstbinnen`, `pakbonnen`, `pakbon`, `projectdocrapport` en de pagina's `/oplevering`, `/pakbon`, `/onderweg` | `server.mjs:250-251`, `server.mjs:1338-1339` |
| Het portaal (`portal.`) | `GET` en `POST /api/licenties` staan in `PORTAAL_EIGENAAR_ROUTES` | `server.mjs:292` |
| De rol stagiair op `app.` | `STAGIAIR_ROUTES` bevat geen route van Onderweg | `server.mjs:327-337`, `server.mjs:1589` |

## Functionaliteiten

Meer dan dertig functionaliteiten: ze staan in submappen per onderdeel van `functionaliteiten/`: `voortgang/`, `scope/`, `oplevering/`, `online-akkoord/`, `pakbon/`, `onderweg/` en `licenties/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PUI-01 | Voortgang van een project lezen | flag `voortgang` (true) | [pui-01-voortgang-lezen.md](functionaliteiten/voortgang/pui-01-voortgang-lezen.md) |
| PUI-02 | De bron van Voortgang instellen | flag `voortgang` (true) | [pui-02-de-bron-instellen.md](functionaliteiten/voortgang/pui-02-de-bron-instellen.md) |
| PUI-03 | Bijwerken uit de sheet | flag `voortgang` (true) | [pui-03-bijwerken-uit-de-sheet.md](functionaliteiten/voortgang/pui-03-bijwerken-uit-de-sheet.md) |
| PUI-04 | De items uit Documentatie in plaats van de sheet | flag `voortgang` (true) | [pui-04-items-uit-documentatie.md](functionaliteiten/voortgang/pui-04-items-uit-documentatie.md) |
| PUI-05 | Status nu: status-PDF en mailvoorstel | flag `voortgang` (true) | [pui-05-status-nu.md](functionaliteiten/voortgang/pui-05-status-nu.md) |
| PUI-06 | De dagronde van Voortgang | flag `voortgang` (true); per bron `dagstatus` (false) | [pui-06-de-dagronde.md](functionaliteiten/voortgang/pui-06-de-dagronde.md) |
| PUI-07 | Voortgang in Mijn DZT | flag `voortgang` (true) | [pui-07-voortgang-in-mijn-dzt.md](functionaliteiten/voortgang/pui-07-voortgang-in-mijn-dzt.md) |
| PUI-08 | Scope en levering lezen | aan | [pui-08-scope-en-levering-lezen.md](functionaliteiten/scope/pui-08-scope-en-levering-lezen.md) |
| PUI-09 | De mastersheet importeren op de opdrachtregel | aan (commando) | [pui-09-mastersheet-importeren.md](functionaliteiten/scope/pui-09-mastersheet-importeren.md) |
| PUI-10 | De huidige scope en het verslag rekenen | aan | [pui-10-scope-rekenen.md](functionaliteiten/scope/pui-10-scope-rekenen.md) |
| PUI-11 | De oplevering per project aan- of uitzetten | per project (rij in `oplevering`) | [pui-11-oplevering-aan-of-uit.md](functionaliteiten/oplevering/pui-11-oplevering-aan-of-uit.md) |
| PUI-12 | De opleverpagina lezen | per project; flag `werk` (false) | [pui-12-opleverpagina-lezen.md](functionaliteiten/oplevering/pui-12-opleverpagina-lezen.md) |
| PUI-13 | Een punt invullen | per project; flag `werk` (false) | [pui-13-een-punt-invullen.md](functionaliteiten/oplevering/pui-13-een-punt-invullen.md) |
| PUI-14 | Een eigen punt toevoegen | per project; flag `werk` (false) | [pui-14-een-eigen-punt.md](functionaliteiten/oplevering/pui-14-een-eigen-punt.md) |
| PUI-15 | De algemene opmerking | per project; flag `werk` (false) | [pui-15-de-algemene-opmerking.md](functionaliteiten/oplevering/pui-15-de-algemene-opmerking.md) |
| PUI-16 | Extra werk en gebeurtenissen in het rapport | per project; flag `werk` (false) | [pui-16-extra-werk-en-gebeurtenissen.md](functionaliteiten/oplevering/pui-16-extra-werk-en-gebeurtenissen.md) |
| PUI-17 | Ondertekenen op het toestel | per project; flag `werk` (false) | [pui-17-ondertekenen.md](functionaliteiten/oplevering/pui-17-ondertekenen.md) |
| PUI-18 | Afronden zonder handtekening | per project; alleen de eigenaar | [pui-18-afronden-zonder-handtekening.md](functionaliteiten/oplevering/pui-18-afronden-zonder-handtekening.md) |
| PUI-19 | Het opleverrapport als PDF | per project; flag `werk` (false) | [pui-19-opleverrapport-als-pdf.md](functionaliteiten/oplevering/pui-19-opleverrapport-als-pdf.md) |
| PUI-20 | Het projectrapport vanuit Documentatie | flag `werk` (false) | [pui-20-projectrapport-vanuit-documentatie.md](functionaliteiten/oplevering/pui-20-projectrapport-vanuit-documentatie.md) |
| PUI-21 | Heropenen | per project; alleen de eigenaar | [pui-21-heropenen.md](functionaliteiten/oplevering/pui-21-heropenen.md) |
| PUI-22 | Mailvoorstel na tekenen of afronden | per project | [pui-22-mailvoorstel-na-oplevering.md](functionaliteiten/oplevering/pui-22-mailvoorstel-na-oplevering.md) |
| PUI-23 | De oplevering in Mijn DZT | per project | [pui-23-oplevering-in-mijn-dzt.md](functionaliteiten/oplevering/pui-23-oplevering-in-mijn-dzt.md) |
| PUI-24 | Uitnodigen voor het online akkoord | alleen de eigenaar; mail achter flag `oplevering.akkoord.mail` (false) | [pui-24-uitnodigen.md](functionaliteiten/online-akkoord/pui-24-uitnodigen.md) |
| PUI-25 | Een code vragen en binnenkomen | publiek; mail achter flag `oplevering.akkoord.mail` (false) | [pui-25-code-en-binnenkomen.md](functionaliteiten/online-akkoord/pui-25-code-en-binnenkomen.md) |
| PUI-26 | Het rapport lezen en akkoord geven | publiek, na de code | [pui-26-rapport-lezen-en-akkoord.md](functionaliteiten/online-akkoord/pui-26-rapport-lezen-en-akkoord.md) |
| PUI-27 | De mails van het online akkoord | schaduw (flag `oplevering.akkoord.mail`, false) | [pui-27-de-mails-van-het-akkoord.md](functionaliteiten/online-akkoord/pui-27-de-mails-van-het-akkoord.md) |
| PUI-28 | Alle pakbonnen | flag `werk` (false) | [pui-28-alle-pakbonnen.md](functionaliteiten/pakbon/pui-28-alle-pakbonnen.md) |
| PUI-29 | De pakbon van een project voorbereiden | flag `werk` (false) | [pui-29-pakbon-voorbereiden.md](functionaliteiten/pakbon/pui-29-pakbon-voorbereiden.md) |
| PUI-30 | Een pakbon maken | alleen de eigenaar | [pui-30-een-pakbon-maken.md](functionaliteiten/pakbon/pui-30-een-pakbon-maken.md) |
| PUI-31 | De PDF van een pakbon | flag `werk` (false) | [pui-31-pdf-van-een-pakbon.md](functionaliteiten/pakbon/pui-31-pdf-van-een-pakbon.md) |
| PUI-32 | De getekende pakbon uploaden en openen | flag `werk` (false) | [pui-32-getekende-pakbon.md](functionaliteiten/pakbon/pui-32-getekende-pakbon.md) |
| PUI-33 | Onderweg lezen | flag `werk` (false) | [pui-33-onderweg-lezen.md](functionaliteiten/onderweg/pui-33-onderweg-lezen.md) |
| PUI-34 | Binnen afvinken met foto | flag `werk` (false) | [pui-34-binnen-met-foto.md](functionaliteiten/onderweg/pui-34-binnen-met-foto.md) |
| PUI-35 | Een licentie binnen zonder foto | flag `werk` (false) | [pui-35-licentie-binnen-zonder-foto.md](functionaliteiten/onderweg/pui-35-licentie-binnen-zonder-foto.md) |
| PUI-36 | Binnen ongedaan maken | flag `werk` (false) | [pui-36-binnen-ongedaan.md](functionaliteiten/onderweg/pui-36-binnen-ongedaan.md) |
| PUI-37 | Een los pakket koppelen of weghalen | flag `werk` (false) | [pui-37-los-pakket-koppelen-of-weghalen.md](functionaliteiten/onderweg/pui-37-los-pakket-koppelen-of-weghalen.md) |
| PUI-38 | De foto van Binnen openen | flag `werk` (false) | [pui-38-foto-openen.md](functionaliteiten/onderweg/pui-38-foto-openen.md) |
| PUI-39 | De verzendmail op Onderweg | beleid `ontvangst.verzendmail` (schaduw) | [pui-39-de-verzendmail.md](functionaliteiten/onderweg/pui-39-de-verzendmail.md) |
| PUI-40 | Melding bij Binnen: belletje en push | aan | [pui-40-melding-bij-binnen.md](functionaliteiten/onderweg/pui-40-melding-bij-binnen.md) |
| PUI-41 | Licenties uit de mail lezen: de licentieronde | aan | [pui-41-de-licentieronde.md](functionaliteiten/licenties/pui-41-de-licentieronde.md) |
| PUI-42 | Klant en project koppelen aan een SLC | aan | [pui-42-koppelen-aan-klant-en-project.md](functionaliteiten/licenties/pui-42-koppelen-aan-klant-en-project.md) |
| PUI-43 | Welke licentierij actueel is | aan | [pui-43-welke-rij-actueel-is.md](functionaliteiten/licenties/pui-43-welke-rij-actueel-is.md) |
| PUI-44 | Licentie vanzelf binnen | beleid `orders.inkoopstatus` (stand niet in deze module) | [pui-44-licentie-vanzelf-binnen.md](functionaliteiten/licenties/pui-44-licentie-vanzelf-binnen.md) |
| PUI-45 | Het licentieoverzicht | alleen de eigenaar | [pui-45-het-licentieoverzicht.md](functionaliteiten/licenties/pui-45-het-licentieoverzicht.md) |
| PUI-46 | Een licentie met de hand vastleggen | alleen de eigenaar | [pui-46-licentie-met-de-hand.md](functionaliteiten/licenties/pui-46-licentie-met-de-hand.md) |
| PUI-47 | Licenties en Care Plus op de projectpagina | aan | [pui-47-licenties-op-de-projectpagina.md](functionaliteiten/licenties/pui-47-licenties-op-de-projectpagina.md) |
| PUI-48 | Herinnering in de inbox bij afloop | aan | [pui-48-herinnering-in-de-inbox.md](functionaliteiten/licenties/pui-48-herinnering-in-de-inbox.md) |
| PUI-49 | De afloopmail aan de eigenaar | flag `licentie.mail` (true) | [pui-49-de-afloopmail.md](functionaliteiten/licenties/pui-49-de-afloopmail.md) |
| PUI-50 | De Care-melding van Milestone | aan | [pui-50-de-care-melding.md](functionaliteiten/licenties/pui-50-de-care-melding.md) |
| PUI-51 | De droogloop van de licentieronde | aan (commando) | [pui-51-droogloop.md](functionaliteiten/licenties/pui-51-droogloop.md) |
| PUI-52 | Licenties importeren uit een plan | aan (commando) | [pui-52-licenties-importeren-uit-een-plan.md](functionaliteiten/licenties/pui-52-licenties-importeren-uit-een-plan.md) |

Over de stand: de vlag `werk` begint op false (`migraties/1020-werk.sql:135`); de routes van oplevering, pakbon en Onderweg geven zonder die vlag 404 (`oplevering/oplevering.mjs:214`, `pakbon/pakbon.mjs:90`, `ontvangst/ontvangst.mjs:115`). Of hij in productie aan staat, is `[onbekend]`.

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

Geen bestand `offline-en-toestellen.md`: de module bewaart niets op het toestel en heeft geen wachtrij; tekenen weigert zonder verbinding (`oplevering/scherm.js:151`) en de sessie van het akkoord staat alleen in het geheugen van de pagina (`oplevering/akkoord.js:1-2`).

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/licentie-import.mjs` | `uitrol-en-bewaking` | 1 | 1 |
| `scripts/oplevering.mjs` | `uitrol-en-bewaking` | 1 | 1 |
