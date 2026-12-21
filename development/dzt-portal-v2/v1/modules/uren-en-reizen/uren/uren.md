# Module: Uren

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent, proefmodule voor het sjabloon), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in `~/Projects/dzt-portal` op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap.
Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering bij die bewering.

## Wat het is

De module Uren laat een medewerker zijn gewerkte tijd per dag vastleggen op een project en een taak, zijn week indienen en laat een beoordelaar die week goedkeuren of terugsturen. Na goedkeuren liggen de regels vast en kan alleen nog een correctieregel erbij. Er zijn twee schermen voor hetzelfde werk: het scherm Uren in Command (`app.js`, `#uren`) en de losse Uren-app (`urenapp/`, pad `/urenapp`, op de host `uren.dztechnologies.dev` het enige scherm). Daaromheen staan voorstellen uit de eigen Google-agenda, twee automaten die uren uit de agenda schrijven, een import uit CSV of Excel, een timer, tarieven, rapporten met export, een herinnering per push en een offline kopie met wachtrij.

## Afbakening en bestanden

Erbij: uren schrijven, wijzigen en wissen; de weekroute (indienen, intrekken, terugsturen, goedkeuren, corrigeren); de timer; tarieven per uur; agendasuggesties en urenvoorstellen; de twee automaten; de import; de Uren-app met haar eigen routes, de reisrij (het reisuur bij een klantuur), de herinnering en offline; het urendeel van Command; de rapporten en exports van uren.

Niet erbij (zie [koppelingen](koppelingen.md)): ritten en reiskosten, het vertrekadres en de routeberekening, declaraties (bonnen), verlof, payroll, facturen, de Team-MCP (`urenmcp/`), de Harvest-import, de stamdata klanten, projecten en taken, de Google-koppeling zelf (`agenda.mjs`), het pushsysteem (`push.mjs`) en Learning.

| Bestand | Rol | Regels |
|---|---|---|
| `uren.mjs` | Weekstatus, goedkeuren, correctie, timer, tarieven, agenda, voorstellen, de twee automaten, de keuring van een uurregel (`uurInvoer`) en de taakkoppeling (`koppelTaak`) | 1061 |
| `server.mjs` | De routes `GET/POST /api/uren`, `PUT/DELETE /api/uren/:id`, `GET /api/rapport` met CSV, de host `uren.`, de rol stagiair, de mutatielaag (`muteer`) en de drie achtergrondtaken | 2411 (deel) |
| `urenimport.mjs` | Import uit CSV of Excel met een eigen xlsx-lezer | 218 |
| `urenapp/routes.mjs` | De routes van de Uren-app: stuk (uur plus rit), kopie, rapport, Zeg het, Ik ben bij en Klaar, reisrij, plek, push, offline-vlag | 461 |
| `urenapp/herinnering.mjs` | De ronde van de herinnering om 17:00 | 75 |
| `urenapp/zeg.mjs` | Prompt en keuring van Zeg het | 40 |
| `urenapp/logica.js` | Rekenregels van het scherm (`UrenLogica`), ook gebruikt door `app.js` | 320 |
| `urenapp/offline.js` | Kopie en wachtrij op het toestel (`UrenOffline`) | 199 |
| `urenapp/sw.js` | Servicewerker: push, schil in de cache | 105 |
| `urenapp/urenapp.html` | De pagina van de Uren-app met eigen CSS | 186 |
| `urenapp/urenapp.js` | Het scherm van de Uren-app | 1717 |
| `urenapp/urenapp.webmanifest` | Manifest voor het beginscherm | 15 |
| `app.js` | Het scherm Uren, Beoordelen, Tarieven en Overzicht in Command; de wachtrij van Command | 10624 (deel) |
| `scripts/uren.mjs` | De schakelaars van Uren zetten en lezen op de server | 79 (deel) |
| `migraties/009-uren-week.sql` | `uur_week`, `timer`, `tarief`, kolommen op `uur`, rechten | 78 |
| `migraties/010-agenda-per-persoon.sql` | `gebruiker.agenda_auto`, `agenda_auto_run` | 14 |
| `migraties/029-uren-assistent.sql` | `uur.bron`, `uur_assistent`, vlag `uren.automatisch` | 21 |
| `migraties/991-stagiair-uren.sql` | `uur.eigen` voor de stagiair, `learning.profiel.keurder`, `learning.urenkeurder` | 21 |
| `migraties/996-urenapp.sql` | `rit.eigen` voor de stagiair, `app_feedback` | 15 |
| `migraties/998-uren-herinnering.sql` | `push_toestel.uren`, `uren_herinnering_dag`, `timer.plek`, twee vlaggen | 23 |
| `migraties/1153-uur-bron-agenda.sql` | `uur.bron` mag ook `agenda-automatisch` zijn | 6 |
| `migraties/1155-uren-reisvraag.sql` | Vlag `uren.reisvraag` | 7 |
| `migraties/1185-reisrij.sql` | `rit.reis`, `uur.reis_van`, `plek`, twee vlaggen | 29 |
| `migraties/1188-uren-offline.sql` | Twee vlaggen voor offline | 8 |
| `migraties/1201-uren-opmerking.sql` | Inbox-melding bij een opmerking | 12 |
| `migraties/1520-uren-per-taak.sql` | `projectstap_uur` | 27 |
| `urenapp/toets.mjs` | Moduletoets van de Uren-app | 911 |
| `toets.mjs` | Het urendeel van de hoofdtoets | 3108 (deel) |
| `toets-uren-reis-agenda.mjs` | Agenda van drie dagen als vaste invoer voor `toets.mjs` | 71 |

Gelezen, helemaal: `uren.mjs`, `urenimport.mjs`, alle negen bestanden in `urenapp/` behalve `toets.mjs`, `toets-uren-reis-agenda.mjs`, de twaalf migraties hierboven, `docs/module-1-uren-opdracht.md`.

Gelezen, deels: `server.mjs` (regels 220-246, 322-335, 505-600, 640-760, 1105-1184, 1206-1220, 1583-1592, 1616-1646, 2108-2120, 2378-2398 en de regels die op `uren`, `uur` of `timer` zoeken oplevert); `app.js` (111-160, 238-250, 335-345, 560-1314, 1583-1680, 3796-3812, 5096-5300); `toets.mjs` en `urenapp/toets.mjs` (de kopregels van de blokken, niet elke bewering); `CLAUDE.md` (194-221, 327-334, 577-590, 1672-1701, 2079-2215, 3115-3122, 3868-3880); `hulp.mjs` (7-11, 33, 40-59); `scripts/uren.mjs` (1-75); `mcp.mjs` (1-20, 50-90); `achtergrond.mjs` (136-158); de migraties 001, 002, 003, 004, 1020, 1105, 1111 en 1560 op de regels over `uur`.

Niet gelezen: `agenda.mjs`, `ritten.mjs`, `vertrekadres.mjs`, `push.mjs`, `dag/kern.mjs`, `dag/voorbereiding.mjs`, `vandaag/dag.mjs`, `learning/dagplan.mjs`, `ritten/schermen.js`, `dzt-schil.js`, `inbox.js`, `urenmcp/`, `harvest.mjs`, `facturen.mjs`, `docs/oplevering-module-1.md` (buiten de afbakening of alleen als koppeling genoemd); de plannen in `plannen/` waar de code naar verwijst (die staan buiten de repo).

## Wie mag wat

De rij rol per recht komt uit de migraties. Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `uur.eigen` (medewerker, manager, admin, stagiair, techlead) | Eigen uren schrijven, wijzigen en wissen; eigen week indienen en intrekken; agenda overnemen; urenvoorstellen lezen en wegvegen; agenda koppelen; Zeg het; meldingen per toestel | `uren.mjs:60`, `uren.mjs:104`, `uren.mjs:115`, `uren.mjs:841`, `uren.mjs:948`, `uren.mjs:959`, `uren.mjs:1002`, `urenapp/routes.mjs:285`, `urenapp/routes.mjs:431`; rollen: `migraties/003-identiteit-en-rechten.sql:15-20`, `migraties/991-stagiair-uren.sql:8`, `migraties/1560-techlead-rechten.sql:27` |
| `uur.alle.lezen` (manager, finance, admin, techlead) | Uren en weken van anderen lezen; het rapport van iedereen; de projectexport van iedereen; de lijst gebruikers in `GET /api/lijsten` | `server.mjs:567-570`, `uren.mjs:793-794`, `urenapp/routes.mjs:212`, `urenapp/routes.mjs:222-224`, `server.mjs:533`; rollen: `migraties/003-identiteit-en-rechten.sql:16-20`, `migraties/1560-techlead-rechten.sql:25` |
| `uur.alle.schrijven` (admin, techlead) | Uren voor een ander schrijven, wijzigen en wissen; de week van een ander indienen; importeren voor een ander | `uren.mjs:60`, `uren.mjs:104`, `uren.mjs:115`, `urenimport.mjs:168`; rollen: `migraties/003-identiteit-en-rechten.sql:20`, `migraties/1560-techlead-rechten.sql:26` |
| `uur.goedkeuren` (admin, manager, techlead) | Een week goedkeuren of terugsturen; een goedgekeurde regel corrigeren. Nooit de eigen week of de eigen uren | `uren.mjs:826-828`, `uren.mjs:842`, `uren.mjs:856-860`; rollen: `migraties/009-uren-week.sql:69`, `migraties/1560-techlead-rechten.sql:28` |
| De eigenaar (e-mail gelijk aan `EIGENAAR`, met `cc.eigenaar` en `uur.goedkeuren`) | Zijn eigen week goedkeuren en zijn eigen uren corrigeren | `uren.mjs:771`, `uren.mjs:828`, `uren.mjs:860`, `server.mjs:316` |
| De keurder van een stagiair | De week van iemand met de rol stagiair of op een stagiairsroute keurt alleen de eigenaar of de begeleider uit `learning.urenkeurder` | `uren.mjs:774-777`, `uren.mjs:829`, `uren.mjs:843`, `uren.mjs:861`, `migraties/991-stagiair-uren.sql:10-17` |
| `tarief.lezen`, `tarief.schrijven` | Tarieven lezen en toevoegen; de tariefkolommen in `GET /api/uren` en in de CSV van het overzicht. De server laat rechten die met `tarief.` beginnen alleen bij het account van de eigenaar | `uren.mjs:914`, `uren.mjs:922`, `server.mjs:573`, `server.mjs:1627`, `server.mjs:321-322`, `server.mjs:524`; rollen: `migraties/009-uren-week.sql:70` |
| `rapport.alle` (manager, finance, admin) | Het overzicht (`GET /api/rapport`) over alle medewerkers; zonder dit recht alleen de eigen uren | `server.mjs:734`, `server.mjs:1625-1626`, `migraties/003-identiteit-en-rechten.sql:16-20` |
| `rit.eigen` | Bij een stuk in de Uren-app ook de rit schrijven; de reisrij; de reisvraag achteraf; het adres van een plek | `urenapp/routes.mjs:85`, `urenapp/routes.mjs:325`, `urenapp/routes.mjs:372`, `urenapp/routes.mjs:414` |
| `rit.overzicht` | De km-vergoeding in het rapport van de Uren-app | `urenapp/routes.mjs:229-231` |
| `werk.gebruiken` | Elke taak of elk ticket aan een uur hangen; zonder dit recht alleen wat op de eigen naam staat. Als projectleider met dit recht: de projectexport van iedereen op het eigen project | `uren.mjs:81`, `urenapp/routes.mjs:167`, `urenapp/routes.mjs:212` |
| Het agent-account (`ik.agent`) | Geen Zeg het, reisrij, plek of push | `urenapp/routes.mjs:285`, `urenapp/routes.mjs:343`, `urenapp/routes.mjs:372`, `urenapp/routes.mjs:414`, `urenapp/routes.mjs:431` |
| De module Uren per persoon uit | Alle rechten die met `uur.` of `rapport.` beginnen vallen voor die persoon weg; de automaat slaat hem over | `hulp.mjs:46`, `hulp.mjs:59`, `uren.mjs:737-744` |
| De host `uren.dztechnologies.dev` | Alleen de paden in `UREN_PAD` en `UREN_SCHIL` bestaan; de rest geeft 404 | `server.mjs:238-242`, `server.mjs:1335-1336` |
| De rol stagiair op `app.dztechnologies.dev` | Alleen de routes in `STAGIAIR_ROUTES`; daarin staan `uren`, `timer`, `agenda`, `agendakoppeling`, `urenvoorstel`, `weken`, `rapport`, `indienen` en `terugsturen` | `server.mjs:327-329`, `server.mjs:337`, `server.mjs:1589` |

Routes zonder eigen rechtencontrole die alleen gegevens van de aanvrager geven: `GET /api/timer` (`uren.mjs:881-883`), `GET /api/agenda` (`uren.mjs:935-946`), `GET /api/agendakoppeling` (`uren.mjs:996-1000`), `GET /api/urenkopie` (`urenapp/routes.mjs:176`), `GET /api/urenbij` (`urenapp/routes.mjs:308-309`), `GET /api/urenoffline` (`urenapp/routes.mjs:341`), `GET /api/urenrapport` (beperkt zelf tot de aanvrager, `urenapp/routes.mjs:222-224`).

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| URN-01 | Uren van een periode lezen | aan | [urn-01-uren-van-een-periode-lezen.md](functionaliteiten/urn-01-uren-van-een-periode-lezen.md) |
| URN-02 | Een uur schrijven | aan | [urn-02-een-uur-schrijven.md](functionaliteiten/urn-02-een-uur-schrijven.md) |
| URN-03 | Een uur wijzigen | aan; scherm doorgestuurd | [urn-03-een-uur-wijzigen.md](functionaliteiten/urn-03-een-uur-wijzigen.md) |
| URN-04 | Een uur wissen | aan | [urn-04-een-uur-wissen.md](functionaliteiten/urn-04-een-uur-wissen.md) |
| URN-05 | Een uur aan een taak of ticket hangen | aan | [urn-05-een-uur-aan-een-taak-of-ticket-hangen.md](functionaliteiten/urn-05-een-uur-aan-een-taak-of-ticket-hangen.md) |
| URN-06 | Weekstatus en weekoverzicht lezen | aan | [urn-06-weekstatus-en-weekoverzicht-lezen.md](functionaliteiten/urn-06-weekstatus-en-weekoverzicht-lezen.md) |
| URN-07 | Een week indienen | aan | [urn-07-een-week-indienen.md](functionaliteiten/urn-07-een-week-indienen.md) |
| URN-08 | Een week intrekken of terugsturen | aan | [urn-08-een-week-intrekken-of-terugsturen.md](functionaliteiten/urn-08-een-week-intrekken-of-terugsturen.md) |
| URN-09 | Een week goedkeuren | aan | [urn-09-een-week-goedkeuren.md](functionaliteiten/urn-09-een-week-goedkeuren.md) |
| URN-10 | Melding bij een beoordeelde week | aan | [urn-10-melding-bij-een-beoordeelde-week.md](functionaliteiten/urn-10-melding-bij-een-beoordeelde-week.md) |
| URN-11 | Een goedgekeurde regel corrigeren | aan; scherm doorgestuurd | [urn-11-een-goedgekeurde-regel-corrigeren.md](functionaliteiten/urn-11-een-goedgekeurde-regel-corrigeren.md) |
| URN-12 | Timer | aan | [urn-12-timer.md](functionaliteiten/urn-12-timer.md) |
| URN-13 | Tarieven per uur | aan | [urn-13-tarieven-per-uur.md](functionaliteiten/urn-13-tarieven-per-uur.md) |
| URN-14 | Overzicht van uren en CSV | aan; scherm doorgestuurd | [urn-14-overzicht-van-uren-en-csv.md](functionaliteiten/urn-14-overzicht-van-uren-en-csv.md) |
| URN-15 | Beoordelen: de lijst van ingediende weken | doorgestuurd | [urn-15-beoordelen-de-lijst-van-ingediende-weken.md](functionaliteiten/urn-15-beoordelen-de-lijst-van-ingediende-weken.md) |
| URN-16 | Uren importeren uit CSV of Excel | aan; scherm doorgestuurd | [urn-16-uren-importeren-uit-csv-of-excel.md](functionaliteiten/urn-16-uren-importeren-uit-csv-of-excel.md) |
| URN-17 | De eigen Google-agenda koppelen en ontkoppelen | aan | [urn-17-de-eigen-google-agenda-koppelen-en-ontkoppelen.md](functionaliteiten/urn-17-de-eigen-google-agenda-koppelen-en-ontkoppelen.md) |
| URN-18 | Agendasuggesties lezen | aan; scherm doorgestuurd | [urn-18-agendasuggesties-lezen.md](functionaliteiten/urn-18-agendasuggesties-lezen.md) |
| URN-19 | Project- en taakvoorstel bij een titel | aan | [urn-19-project-en-taakvoorstel-bij-een-titel.md](functionaliteiten/urn-19-project-en-taakvoorstel-bij-een-titel.md) |
| URN-20 | Agenda overnemen op eigen klik | aan; scherm doorgestuurd | [urn-20-agenda-overnemen-op-eigen-klik.md](functionaliteiten/urn-20-agenda-overnemen-op-eigen-klik.md) |
| URN-21 | Agenda automatisch overnemen per medewerker | aan | [urn-21-agenda-automatisch-overnemen-per-medewerker.md](functionaliteiten/urn-21-agenda-automatisch-overnemen-per-medewerker.md) |
| URN-22 | Urenvoorstellen per dag of periode | aan; reisvraag achter flag | [urn-22-urenvoorstellen-per-dag-of-periode.md](functionaliteiten/urn-22-urenvoorstellen-per-dag-of-periode.md) |
| URN-23 | Een voorstel wegvegen | aan | [urn-23-een-voorstel-wegvegen.md](functionaliteiten/urn-23-een-voorstel-wegvegen.md) |
| URN-24 | De reisvraag uit de agenda (achter een vlag) | flag `uren.reisvraag` (false); scherm doorgestuurd | [urn-24-de-reisvraag-uit-de-agenda-achter-een-vlag.md](functionaliteiten/urn-24-de-reisvraag-uit-de-agenda-achter-een-vlag.md) |
| URN-25 | De assistent schrijft zekere uren voor de eigenaar | schaduw (flag `uren.automatisch`, false) | [urn-25-de-assistent-schrijft-zekere-uren-voor-de-eigenaar.md](functionaliteiten/urn-25-de-assistent-schrijft-zekere-uren-voor-de-eigenaar.md) |
| URN-26 | De Uren-app als eigen schil | aan | [urn-26-de-uren-app-als-eigen-schil.md](functionaliteiten/urn-26-de-uren-app-als-eigen-schil.md) |
| URN-27 | Mijn week: het weekbeeld | aan | [urn-27-mijn-week-het-weekbeeld.md](functionaliteiten/urn-27-mijn-week-het-weekbeeld.md) |
| URN-28 | Een stuk schrijven of aanpassen in de Uren-app | aan; reis achter flag | [urn-28-een-stuk-schrijven-of-aanpassen-in-de-uren-app.md](functionaliteiten/urn-28-een-stuk-schrijven-of-aanpassen-in-de-uren-app.md) |
| URN-29 | Een stuk weghalen in de Uren-app | aan | [urn-29-een-stuk-weghalen-in-de-uren-app.md](functionaliteiten/urn-29-een-stuk-weghalen-in-de-uren-app.md) |
| URN-30 | Zoals gisteren en Zoals vorige keer | aan | [urn-30-zoals-gisteren-en-zoals-vorige-keer.md](functionaliteiten/urn-30-zoals-gisteren-en-zoals-vorige-keer.md) |
| URN-31 | Ja, Aanpassen of Nee op een voorstel in de Uren-app | aan; reis achter flag | [urn-31-ja-aanpassen-of-nee-op-een-voorstel-in-de-uren-app.md](functionaliteiten/urn-31-ja-aanpassen-of-nee-op-een-voorstel-in-de-uren-app.md) |
| URN-32 | Zeg het | aan | [urn-32-zeg-het.md](functionaliteiten/urn-32-zeg-het.md) |
| URN-33 | Ik ben bij… en Klaar | aan; reis achter flag | [urn-33-ik-ben-bij-en-klaar.md](functionaliteiten/urn-33-ik-ben-bij-en-klaar.md) |
| URN-34 | De reisrij: soort reis en reisuur bij een klantuur (achter een vlag) | flag `uren.reisrij` (false) | [urn-34-de-reisrij-soort-reis-en-reisuur-bij-een-klantuur-achter-een.md](functionaliteiten/urn-34-de-reisrij-soort-reis-en-reisuur-bij-een-klantuur-achter-een.md) |
| URN-35 | De reisvraag achteraf op de dag | flag `uren.reisrij` (false) | [urn-35-de-reisvraag-achteraf-op-de-dag.md](functionaliteiten/urn-35-de-reisvraag-achteraf-op-de-dag.md) |
| URN-36 | Het adres van een plek vastleggen | flag `uren.reisrij` (false) | [urn-36-het-adres-van-een-plek-vastleggen.md](functionaliteiten/urn-36-het-adres-van-een-plek-vastleggen.md) |
| URN-37 | Rapport in de Uren-app | aan | [urn-37-rapport-in-de-uren-app.md](functionaliteiten/urn-37-rapport-in-de-uren-app.md) |
| URN-38 | Uren per project exporteren | aan | [urn-38-uren-per-project-exporteren.md](functionaliteiten/urn-38-uren-per-project-exporteren.md) |
| URN-39 | Herinnering bij een lege dag | schaduw (flag `uren.herinnering`, false) | [urn-39-herinnering-bij-een-lege-dag.md](functionaliteiten/urn-39-herinnering-bij-een-lege-dag.md) |
| URN-40 | Meldingen per toestel aan- en uitzetten | aan | [urn-40-meldingen-per-toestel-aan-en-uitzetten.md](functionaliteiten/urn-40-meldingen-per-toestel-aan-en-uitzetten.md) |
| URN-41 | Offline in de Uren-app: kopie en wachtrij (achter een vlag) | flag `uren.offline` (false) | [urn-41-offline-in-de-uren-app-kopie-en-wachtrij-achter-een-vlag.md](functionaliteiten/urn-41-offline-in-de-uren-app-kopie-en-wachtrij-achter-een-vlag.md) |
| URN-42 | Offline in Command: uren in de wachtrij | aan; scherm doorgestuurd | [urn-42-offline-in-command-uren-in-de-wachtrij.md](functionaliteiten/urn-42-offline-in-command-uren-in-de-wachtrij.md) |
| URN-43 | Instellingen in de Uren-app | aan | [urn-43-instellingen-in-de-uren-app.md](functionaliteiten/urn-43-instellingen-in-de-uren-app.md) |
| URN-44 | Hulp, feedback en links naar andere schillen | aan | [urn-44-hulp-feedback-en-links-naar-andere-schillen.md](functionaliteiten/urn-44-hulp-feedback-en-links-naar-andere-schillen.md) |
| URN-45 | Het scherm Uren in Command | doorgestuurd | [urn-45-het-scherm-uren-in-command.md](functionaliteiten/urn-45-het-scherm-uren-in-command.md) |
| URN-46 | De schakelaars van Uren zetten op de server | aan | [urn-46-de-schakelaars-van-uren-zetten-op-de-server.md](functionaliteiten/urn-46-de-schakelaars-van-uren-zetten-op-de-server.md) |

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
| `scripts/uren.mjs` | `uitrol-en-bewaking` | 1 | 1 |
