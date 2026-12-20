# Module: Ritten en reiskosten

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module legt per agendapunt of per dag vast hoe een medewerker reisde, waarmee betaald is en hoeveel km hij reed (`ritten.mjs:1-7`). Het portaal stelt de km voor met een route vanaf het eigen vertrekadres (`vertrekadres.mjs:1-10`). Daaromheen staan het maandoverzicht Ritten en bonnen, tarieven voor vergoeding en doorbelasting, een export voor de salarisadministratie, het inlezen en koppelen van Amex, Ritten nalopen en de reiskosten per project met een automaat die buitenlandreizen uit de mail herkent (`reiskosten.mjs:1-14`). De schermen staan in de Uren-app (`/urenapp#ritten`, `/urenapp#ritnalopen`), in het portaalmenu onder Bedrijf (`dzt-schil.js:683`), in Command (doorgestuurd, `app.js:121`) en op de projectpagina in Werk (`werk/scherm.js:3793`, `werk/scherm.js:3831`).

## Afbakening en bestanden

Erbij: de rit (maken, wijzigen, weghalen, corrigeren), het blok Reizen en het ritvenster in Command, het vertrekadres, de routeberekening, Ritten nalopen, het maandoverzicht, km-tarieven en doorbelasting, de export voor salaris, Amex inlezen en koppelen, de reiskosten bij een buitenlandreis en de reiskosten per project.

Niet erbij (zie [koppelingen](koppelingen.md)): de reisrij, de reisvraag en de rit bij een stuk in de Uren-app (module Uren, URN-24, URN-28, URN-34, URN-35, URN-36); de bonnen en de declaratiebundel (module Declaraties); AMEX per periode, indelen en het voorstel van het model (module Bank en AMEX); het factuurvoorstel (module Facturen); payroll (module Payroll); het werkblok en de todo (module Mail naar werk); de projectpagina zelf (module Projecten); `adresteller.mjs` (verkeerd ingedeeld, zie [open vragen](open-vragen.md)).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `ritten.mjs` | Routes van ritten, overzicht, export, tarieven, doorbelasting en Amex; `openRitten`, `koppelAmex`, `kmBedrag`, `TARIEF_OP`, `DOORBELAST_OP` | 451 |
| `ritnalopen.mjs` | `GET /api/ritnalopen` | 56 |
| `vertrekadres.mjs` | Vertrekadres, `GET /api/ritafstand` en de routevraag `echteRoute` | 118 |
| `reiskosten.mjs` | De reiskostenautomaat (`reiskostenRonde`), `reisOverzicht` en de routes `projectreiskosten` | 339 |
| `reiskosten-toets.mjs` | Toets van `reiskosten.mjs` | 199 |
| `ritten/schermen.js` | Schermen Ritten en bonnen en Ritten nalopen, gedeeld door Command en de Uren-app | 262 |
| `adresteller.mjs` | Niet beschreven: hoort niet bij deze module | 58 |
| `server.mjs` | Imports, routes in de router, `UREN_PAD`, `WERK_PAD`, `STAGIAIR_ROUTES`, `PORTAAL_EIGENAAR_ROUTES`, `GELD_RECHT`, `STATISCH`, de taak `reiskosten` | 2411 (deel) |
| `app.js` | Blok Reizen, ritvenster, tariefkaarten, offline wachtrij, doorsturen | 10624 (deel) |
| `urenapp/urenapp.js` | Vertrekadres, Ritten en bonnen en Ritten nalopen in de Uren-app | 1717 (deel) |
| `werk/scherm.js` | Het vak en de tab Reiskosten | 5067 (deel) |
| `dzt-schil.js` | Het menu-item Ritten en bonnen | 1428 (deel) |
| `toets.mjs` | Toetsen van ritten, vertrekadres, export, Amex | 3108 (deel) |
| `migraties/016-ritten.sql` | `rit`, `rit_tarief`, rechten | 42 |
| `migraties/017-ritten-export-factuur-amex.sql` | `rit_export`, `rit_doorbelasting`, `factuur_regel.rit_id`, `amex_import`, `amex_transactie`, `rit.amex_id`, rechten | 63 |
| `migraties/024-vertrekadres.sql` | `gebruiker_vertrekadres` | 10 |
| `migraties/028-rit-parkeerbon.sql` | `declaratie.rit_id` | 6 |
| `migraties/601-rit-betaalwijzen.sql` | `huurauto`, `ns_business`, bedrag optioneel | 13 |
| `migraties/1154-rit-vliegtuig.sql` | `vliegtuig` | 4 |
| `migraties/1187-rit-doel.sql` | `rit.doel` | 5 |
| `migraties/1270-reiskosten-buitenland.sql` | `reis`, `reis_boeking`, concepten, `reis_dagtarief`, beleid | 66 |
| `migraties/1275-reisbudget-verslag-web.sql` | `project.reisbudget_cent`, dagtarief 100 (deel) | 28 |
| `migraties/1276-reis-plek-project.sql` | `reis.project_id`, `reis_plek` | 29 |
| `migraties/1292-reisuur-tarief.sql` | `project.reisuur_cent`, `project.reiskosten_opslag_bp` | 11 |
| `migraties/1325-reiskosten-tab.sql` | `reis_gepland`, soort verzending | 29 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:42-48` (imports), `server.mjs:239` (`UREN_PAD`), `server.mjs:241` (`UREN_SCHIL`), `server.mjs:250` (`WERK_PAD`), `server.mjs:303` (`PORTAAL_EIGENAAR_ROUTES`), `server.mjs:321-322` (`GELD_RECHT`), `server.mjs:330` (`STAGIAIR_ROUTES`), `server.mjs:946`, `server.mjs:950`, `server.mjs:952`, `server.mjs:955` (routes in de router), `server.mjs:1217` (`/ritten-schermen.js`), `server.mjs:1621` (grootte van de Amex-upload), `server.mjs:1924-1935` (taak `reiskosten`); `app.js:116-135` (doorsturen), `app.js:246` en `app.js:562` (menu), `app.js:1680-1883` (Reizen en ritvenster), `app.js:1957-2013` (schermen en tariefkaarten), `app.js:3172-3176` (Tarieven), `app.js:5096`, `app.js:5222`, `app.js:5230`, `app.js:5282`, `app.js:5286`, `app.js:5332` (offline); `urenapp/urenapp.js:627`, `urenapp/urenapp.js:637-692`, `urenapp/urenapp.js:1621-1629`, `urenapp/urenapp.js:1653-1654`, `urenapp/urenapp.js:1712`; `werk/scherm.js:3793-3960`; `dzt-schil.js:683`, `dzt-schil.js:698`.

Gelezen, helemaal: `ritten.mjs`, `ritnalopen.mjs`, `vertrekadres.mjs`, `reiskosten.mjs`, `ritten/schermen.js`, `adresteller.mjs`, de migraties `016`, `017`, `024`, `028`, `601`, `1154`, `1187`, `1270`, `1275`, `1276`, `1292`, `1325`.

Gelezen, deels: `reiskosten-toets.mjs` (regels 1-30 en de kopregels); `server.mjs` (225-250, 295-345, 520-550, 620-628, 935-960, 1217, 1621, 1700-1773, 1840-1940 en wat zoeken op de namen van deze module opleverde); `app.js` (111-145, 240-270, 385-395, 555-570, 810-830, 1680-2019, 3165-3185, 5083-5098, 5218-5232, 5280-5287, 5328-5333); `urenapp/urenapp.js` (93-94, 620-700, 1615-1660, 1705-1717); `werk/scherm.js` (2247, 3790-3960); `dzt-schil.js` (676-700); `toets.mjs` (kopregels en de regels van de blokken 1006-1024, 1387-1392, 1955-2290); `hulp.mjs` (40-60, 74-87); `uren.mjs` (39-44); `geheimen.mjs` (17-22, 59-66); `urenmcp/mcp.mjs` (380-395, 1085-1100); `sleutel-routes.mjs` (1-24); de migraties `996`, `1185`, `1291`, `1560` op de regels over ritten; `CLAUDE.md` (453-523, 728-733, 2079-2110, 3289-3330); `docs/DZT-Command-Center-Bouwplan-Claude-Code.md` (321-332, 1231-1240).

Niet gelezen: `amex/`, `bank.mjs`, `declaraties.mjs` (behalve regels 69 en 105-106), `facturen.mjs`, `payroll/`, `mail/planblok.mjs` (behalve 270-280), `mail/notion-todo.mjs`, `dag/routes.mjs`, `urenapp/routes.mjs`, `vandaag/open.mjs` (alleen regel 357), de rest van `werk/scherm.js`: buiten de afbakening of alleen als koppeling genoemd.

## Wie mag wat

De rij rol per recht komt uit de migraties; de stand in productie is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `rit.eigen` (elke rol met `uur.eigen`; ook stagiair en techlead) | Eigen ritten lezen, maken, wijzigen, weghalen; het km-voorbeeld; de routeberekening; Ritten nalopen | `ritten.mjs:170`, `ritten.mjs:204`, `ritten.mjs:213`, `ritten.mjs:173`, `vertrekadres.mjs:75`, `ritnalopen.mjs:19`; rollen: `migraties/016-ritten.sql:41`, `migraties/996-urenapp.sql:5`, `migraties/1560-techlead-rechten.sql:23` |
| `rit.overzicht` (elke rol met `uur.alle.lezen`; ook techlead) | Ritten van een ander lezen; het maandoverzicht; de km-tarieven en het doorbelastingstarief lezen | `ritten.mjs:170`, `ritten.mjs:256`, `ritten.mjs:370`, `ritten.mjs:437`; rollen: `migraties/016-ritten.sql:42`, `migraties/1560-techlead-rechten.sql:24` |
| `rit.export` (admin, finance) | De export voor salaris zien, maken, als CSV downloaden en op verwerkt zetten | `ritten.mjs:314`, `ritten.mjs:328`, `ritten.mjs:344`, `ritten.mjs:361`; `migraties/017-ritten-export-factuur-amex.sql:63` |
| `uur.goedkeuren` | Een rit van een ander in een goedgekeurde week corrigeren; nooit de eigen | `hulp.mjs:76`, `hulp.mjs:81` |
| `tarief.schrijven` (alleen het account van de eigenaar houdt het) | Km-tarief en doorbelastingstarief toevoegen | `ritten.mjs:375`, `ritten.mjs:442`, `server.mjs:321-322`, `server.mjs:524` |
| `factuur.lezen` | Het doorbelastingstarief lezen | `ritten.mjs:370` |
| De eigenaar (`cc.eigenaar` en het e-mailadres van de eigenaar, niet het agent-account) | Amex inlezen, koppelen en het Amex-deel van het overzicht; reisbudget, reisuurtarief en opslag; de omschrijving van een kaartregel | `ritten.mjs:169`, `reiskosten.mjs:279`, `reiskosten.mjs:304`, `reiskosten.mjs:232` |
| De projectleider van het project (met `werk.gebruiken`, niet stagiair of partner) | Het vak en de tab Reiskosten; een reis plannen en weghalen | `reiskosten.mjs:268-272`, `reiskosten.mjs:320`, `reiskosten.mjs:332` |
| Iedere ingelogde gebruiker | Het eigen vertrekadres lezen en zetten | `vertrekadres.mjs:52-69` |
| De module Ritten en bonnen per persoon uit | Alle rechten die met `rit.`, `decl.` of `amex.` beginnen vallen weg | `hulp.mjs:47`, `hulp.mjs:59` |
| De host `uren.dztechnologies.dev` | Alleen de routes van deze module in `UREN_PAD`; niet `rittarieven`, `ritdoorbelasting`, `amexinvoer`, `amexkoppel`, `projectreiskosten` | `server.mjs:239` |
| De hosts van Werk | Van deze module alleen `projectreiskosten` | `server.mjs:250` |
| De rol stagiair op `app.dztechnologies.dev` | Alleen `GET`/`POST /api/ritten`, `PUT`/`DELETE /api/ritten/:id` en `GET /api/ritvergoeding` | `server.mjs:330` |

## Functionaliteiten

Eén bestand per functionaliteit, in vier groepen in `functionaliteiten/`: `ritten/` (de rit en de schermen om hem te maken), `vertrekadres-en-route/`, `overzicht-en-export/` (overzicht, tarieven, export, Amex en de schermen) en `reiskosten/` (buitenlandreizen en reiskosten per project).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| RIT-01 | Ritten van een periode lezen | aan | [rit-01-ritten-van-een-periode-lezen.md](functionaliteiten/ritten/rit-01-ritten-van-een-periode-lezen.md) |
| RIT-02 | Een rit vastleggen | aan | [rit-02-een-rit-vastleggen.md](functionaliteiten/ritten/rit-02-een-rit-vastleggen.md) |
| RIT-03 | Een rit wijzigen | aan | [rit-03-een-rit-wijzigen.md](functionaliteiten/ritten/rit-03-een-rit-wijzigen.md) |
| RIT-04 | Een rit weghalen | aan | [rit-04-een-rit-weghalen.md](functionaliteiten/ritten/rit-04-een-rit-weghalen.md) |
| RIT-05 | Reizen per dag in Mijn uren van Command | doorgestuurd | [rit-05-reizen-per-dag-in-mijn-uren-van-command.md](functionaliteiten/ritten/rit-05-reizen-per-dag-in-mijn-uren-van-command.md) |
| RIT-06 | Het ritvenster in Command | aan; scherm `#uren` doorgestuurd, vanaf Open bereikbaar | [rit-06-het-ritvenster-in-command.md](functionaliteiten/ritten/rit-06-het-ritvenster-in-command.md) |
| RIT-07 | Voorbeeld van de km-vergoeding | aan | [rit-07-voorbeeld-van-de-km-vergoeding.md](functionaliteiten/ritten/rit-07-voorbeeld-van-de-km-vergoeding.md) |
| RIT-08 | Parkeerbonnen bij een rit | aan | [rit-08-parkeerbonnen-bij-een-rit.md](functionaliteiten/ritten/rit-08-parkeerbonnen-bij-een-rit.md) |
| RIT-09 | Ritten offline in de wachtrij van Command | aan; schermen doorgestuurd | [rit-09-ritten-offline-in-de-wachtrij-van-command.md](functionaliteiten/ritten/rit-09-ritten-offline-in-de-wachtrij-van-command.md) |
| RIT-10 | Ritten nalopen | aan | [rit-10-ritten-nalopen.md](functionaliteiten/ritten/rit-10-ritten-nalopen.md) |
| RIT-11 | Het eigen vertrekadres | aan | [rit-11-het-eigen-vertrekadres.md](functionaliteiten/vertrekadres-en-route/rit-11-het-eigen-vertrekadres.md) |
| RIT-12 | Km uit de route | aan (met een sleutel) | [rit-12-km-uit-de-route.md](functionaliteiten/vertrekadres-en-route/rit-12-km-uit-de-route.md) |
| RIT-13 | Een route vragen bij de routedienst | aan (met een sleutel) | [rit-13-een-route-vragen-bij-de-routedienst.md](functionaliteiten/vertrekadres-en-route/rit-13-een-route-vragen-bij-de-routedienst.md) |
| RIT-14 | Het maandoverzicht Ritten en bonnen | aan | [rit-14-het-maandoverzicht-ritten-en-bonnen.md](functionaliteiten/overzicht-en-export/rit-14-het-maandoverzicht-ritten-en-bonnen.md) |
| RIT-15 | Een rit corrigeren na goedkeuring | aan | [rit-15-een-rit-corrigeren-na-goedkeuring.md](functionaliteiten/overzicht-en-export/rit-15-een-rit-corrigeren-na-goedkeuring.md) |
| RIT-16 | Km-tarieven voor de vergoeding | aan | [rit-16-km-tarieven-voor-de-vergoeding.md](functionaliteiten/overzicht-en-export/rit-16-km-tarieven-voor-de-vergoeding.md) |
| RIT-17 | Het doorbelastingstarief per km | aan | [rit-17-het-doorbelastingstarief-per-km.md](functionaliteiten/overzicht-en-export/rit-17-het-doorbelastingstarief-per-km.md) |
| RIT-18 | Door te belasten ritten voor het factuurvoorstel | aan (geen scherm) | [rit-18-door-te-belasten-ritten-voor-het-factuurvoorstel.md](functionaliteiten/overzicht-en-export/rit-18-door-te-belasten-ritten-voor-het-factuurvoorstel.md) |
| RIT-19 | Een export voor de salarisadministratie maken | aan | [rit-19-een-export-voor-de-salarisadministratie-maken.md](functionaliteiten/overzicht-en-export/rit-19-een-export-voor-de-salarisadministratie-maken.md) |
| RIT-20 | De export als CSV en op verwerkt zetten | aan | [rit-20-de-export-als-csv-en-op-verwerkt-zetten.md](functionaliteiten/overzicht-en-export/rit-20-de-export-als-csv-en-op-verwerkt-zetten.md) |
| RIT-21 | Amex inlezen | aan | [rit-21-amex-inlezen.md](functionaliteiten/overzicht-en-export/rit-21-amex-inlezen.md) |
| RIT-22 | Ritten vanzelf aan een Amex-afschrijving koppelen | aan (geen scherm) | [rit-22-ritten-vanzelf-aan-een-amex-afschrijving-koppelen.md](functionaliteiten/overzicht-en-export/rit-22-ritten-vanzelf-aan-een-amex-afschrijving-koppelen.md) |
| RIT-23 | Amex met de hand koppelen | aan | [rit-23-amex-met-de-hand-koppelen.md](functionaliteiten/overzicht-en-export/rit-23-amex-met-de-hand-koppelen.md) |
| RIT-24 | Ritten en bonnen in de Uren-app en het menu | aan; in Command doorgestuurd | [rit-24-ritten-en-bonnen-in-de-uren-app-en-het-menu.md](functionaliteiten/overzicht-en-export/rit-24-ritten-en-bonnen-in-de-uren-app-en-het-menu.md) |
| RIT-25 | Een buitenlandreis herkennen uit de mail | beleid `reiskosten.buitenland` (`schaduw`) | [rit-25-een-buitenlandreis-herkennen-uit-de-mail.md](functionaliteiten/reiskosten/rit-25-een-buitenlandreis-herkennen-uit-de-mail.md) |
| RIT-26 | Boekingen samenvoegen tot een reis | beleid `reiskosten.buitenland` (`schaduw`) | [rit-26-boekingen-samenvoegen-tot-een-reis.md](functionaliteiten/reiskosten/rit-26-boekingen-samenvoegen-tot-een-reis.md) |
| RIT-27 | Na de reis: concepten, todo en werkblok klaarzetten | schaduw (beleid `reiskosten.buitenland`, alleen bij `aan`) | [rit-27-na-de-reis-concepten-todo-en-werkblok-klaarzetten.md](functionaliteiten/reiskosten/rit-27-na-de-reis-concepten-todo-en-werkblok-klaarzetten.md) |
| RIT-28 | Het vak Reiskosten bij een project | aan | [rit-28-het-vak-reiskosten-bij-een-project.md](functionaliteiten/reiskosten/rit-28-het-vak-reiskosten-bij-een-project.md) |
| RIT-29 | De tab Reiskosten van een project | aan | [rit-29-de-tab-reiskosten-van-een-project.md](functionaliteiten/reiskosten/rit-29-de-tab-reiskosten-van-een-project.md) |
| RIT-30 | Reisbudget, reisuurtarief en opslag zetten | aan | [rit-30-reisbudget-reisuurtarief-en-opslag-zetten.md](functionaliteiten/reiskosten/rit-30-reisbudget-reisuurtarief-en-opslag-zetten.md) |
| RIT-31 | Een reis plannen en weghalen | aan | [rit-31-een-reis-plannen-en-weghalen.md](functionaliteiten/reiskosten/rit-31-een-reis-plannen-en-weghalen.md) |

Routes van de bestanden van deze module en waar ze staan:

| Route | Functionaliteit |
|---|---|
| `GET /api/ritten` (`ritten.mjs:181`) | RIT-01 |
| `GET /api/ritvergoeding` (`ritten.mjs:203`) | RIT-07 |
| `POST /api/ritten` (`ritten.mjs:212`) | RIT-02 |
| `PUT /api/ritten/:id` (`ritten.mjs:222`) | RIT-03 |
| `POST /api/ritten/:id/correctie` (`ritten.mjs:235`) | RIT-15 |
| `DELETE /api/ritten/:id` (`ritten.mjs:246`) | RIT-04 |
| `GET /api/rittenoverzicht` (`ritten.mjs:255`) | RIT-14, RIT-23 |
| `GET /api/ritexport` (`ritten.mjs:313`) | RIT-19 |
| `POST /api/ritexport` (`ritten.mjs:327`) | RIT-19 |
| `GET /api/ritexport/:id/csv` (`ritten.mjs:343`) | RIT-20 |
| `POST /api/ritexport/:id/verwerkt` (`ritten.mjs:360`) | RIT-20 |
| `GET /api/ritdoorbelasting` (`ritten.mjs:369`) | RIT-17 |
| `POST /api/ritdoorbelasting` (`ritten.mjs:374`) | RIT-17 |
| `POST /api/amexinvoer` (`ritten.mjs:384`) | RIT-21 |
| `POST /api/amexkoppel` (`ritten.mjs:422`) | RIT-23 |
| `GET /api/rittarieven` (`ritten.mjs:436`) | RIT-16 |
| `POST /api/rittarieven` (`ritten.mjs:441`) | RIT-16 |
| `GET /api/ritnalopen` (`ritnalopen.mjs:18`) | RIT-10 |
| `GET /api/mijnvertrekadres` (`vertrekadres.mjs:52`) | RIT-11 |
| `PUT /api/mijnvertrekadres` (`vertrekadres.mjs:57`) | RIT-11 |
| `GET /api/ritafstand` (`vertrekadres.mjs:74`) | RIT-12 |
| `GET /api/projectreiskosten/:id` (`reiskosten.mjs:282`) | RIT-28 |
| `GET /api/projectreiskosten/:id/overzicht` (`reiskosten.mjs:298`) | RIT-29 |
| `PUT /api/projectreiskosten/:id` (`reiskosten.mjs:303`) | RIT-30 |
| `POST /api/projectreiskosten/:id/gepland` (`reiskosten.mjs:319`) | RIT-31 |
| `POST /api/projectreiskosten/:id/gepland-weg` (`reiskosten.mjs:331`) | RIT-31 |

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
| Open vragen, niet onderzocht en verkeerd ingedeeld | [open-vragen.md](open-vragen.md) |

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.
