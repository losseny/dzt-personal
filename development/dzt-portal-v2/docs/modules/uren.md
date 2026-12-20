# Module: Uren

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent, proefmodule voor het sjabloon), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in `~/Projects/dzt-portal` op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap.
Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering bij die bewering.

## 1. Wat het is

De module Uren laat een medewerker zijn gewerkte tijd per dag vastleggen op een project en een taak, zijn week indienen en laat een beoordelaar die week goedkeuren of terugsturen. Na goedkeuren liggen de regels vast en kan alleen nog een correctieregel erbij. Er zijn twee schermen voor hetzelfde werk: het scherm Uren in Command (`app.js`, `#uren`) en de losse Uren-app (`urenapp/`, pad `/urenapp`, op de host `uren.dztechnologies.dev` het enige scherm). Daaromheen staan voorstellen uit de eigen Google-agenda, twee automaten die uren uit de agenda schrijven, een import uit CSV of Excel, een timer, tarieven, rapporten met export, een herinnering per push en een offline kopie met wachtrij.

## 2. Afbakening en bestanden

Erbij: uren schrijven, wijzigen en wissen; de weekroute (indienen, intrekken, terugsturen, goedkeuren, corrigeren); de timer; tarieven per uur; agendasuggesties en urenvoorstellen; de twee automaten; de import; de Uren-app met haar eigen routes, de reisrij (het reisuur bij een klantuur), de herinnering en offline; het urendeel van Command; de rapporten en exports van uren.

Niet erbij (zie sectie 9): ritten en reiskosten, het vertrekadres en de routeberekening, declaraties (bonnen), verlof, payroll, facturen, de Team-MCP (`urenmcp/`), de Harvest-import, de stamdata klanten, projecten en taken, de Google-koppeling zelf (`agenda.mjs`), het pushsysteem (`push.mjs`) en Learning.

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

## 3. Wie mag wat

De rij rol per recht komt uit de migraties. Welke rechten een rol in productie heeft, is `[onbekend]` (zie `inventaris/06-rechten.md`).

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

## 4. Functionaliteiten

### URN-01 Uren van een periode lezen

- **Wat:** de urenregels in een periode, met klant, project, taak, duur, notitie, kwalificatie, weekstatus, bron, taakkoppeling en reiskoppeling.
- **Wie:** iedereen zijn eigen regels; met `uur.alle.lezen` die van een ander of van iedereen.
- **Waar:** Command `#uren`; Uren-app Mijn week; ook de bron van `GET /api/rapport?csv`.
- **Routes:** `GET /api/uren?van=&tot=&gebruiker=` (`server.mjs:698`, functie `uren` op `server.mjs:564-582`).
- **Regels:** de periode is hooguit 400 dagen (`server.mjs:557-561`). `gebruiker=alle` of een ander id vraagt `uur.alle.lezen` (`server.mjs:567-570`). De kolommen `kosttarief_cent` en `verkooptarief_cent` komen alleen mee met `tarief.lezen` (`server.mjs:573`). De weekstatus komt uit `uur_week`; geen rij is `concept` (`server.mjs:576-579`). De taakkoppeling komt uit `KOPPEL_SQL` (`uren.mjs:98-99`).
- **Gegevens:** leest `uur`, `gebruiker`, `project`, `klant`, `taak`, `uur_week`, `projectstap_uur`, `projectstap`, `werk_uur`, `werkitem`.
- **Toets:** `toets.mjs:453` (AUTH-002 in de kop van het blok).
- **Zekerheid:** `[gecontroleerd]`.

### URN-02 Een uur schrijven

- **Wat:** één nieuwe urenregel op een datum, een project en een taak, met duur in minuten, een notitie en een kwalificatie.
- **Wie:** `uur.eigen` of `uur.alle.schrijven` voor zichzelf; `uur.alle.schrijven` voor een ander.
- **Waar:** Command (venster Uren schrijven, `app.js:912`); alle andere schrijfwegen roepen deze route of `uurInvoer` aan (Uren-app, import, timer, automaten, MCP, Werk, Mail).
- **Routes:** `POST /api/uren` (`server.mjs:699-707`).
- **Regels:** de keuring staat in `uurInvoer` (`uren.mjs:47-66`): geldige datum (`uren.mjs:48`); duur in hele minuten van 1 tot 1440 (`uren.mjs:15`, `uren.mjs:49`); project en taak verplicht (`uren.mjs:50`); notitie hooguit 2000 tekens (`uren.mjs:51`); de taak hoort actief bij een actief project (`uren.mjs:53-55`); zonder opgegeven kwalificatie volgt die uit project en taak, `factureerbaar` kan alleen als project en taak factureerbaar zijn (`uren.mjs:56-57`); de week van die medewerker is niet ingediend of goedgekeurd (`uren.mjs:61`, `uren.mjs:39-44`); samen met wat er al staat hooguit 1440 minuten op die dag (`uren.mjs:63-64`). Optioneel hangt `koppel` het uur aan een taak of ticket (URN-05, `server.mjs:703-704`). Audit `uur.aangemaakt` (`server.mjs:705`).
- **Gegevens:** schrijft `uur`; leest `project`, `project_taak`, `uur_week`; schrijft via `koppelTaak` `projectstap_uur` of `werk_uur`.
- **Toets:** `toets.mjs:453` (weekroute), `toets.mjs:267` (24 uur per dag).
- **Zekerheid:** `[gecontroleerd]`.

### URN-03 Een uur wijzigen

- **Wat:** een bestaande regel aanpassen (medewerker, project, taak, datum, duur, notitie, kwalificatie, taakkoppeling).
- **Wie:** als bij URN-02; een regel van een ander die je niet mag wijzigen geeft 404.
- **Waar:** Command (venster Uren bijwerken, `app.js:1070`). De Uren-app gebruikt deze route niet (zie URN-28).
- **Routes:** `PUT /api/uren/:id` (`server.mjs:708-720`).
- **Regels:** `row_version` is verplicht en moet gelijk zijn aan de opgeslagen versie, anders 409 (`server.mjs:709-711`). De regel mag niet vergrendeld zijn en de week van de oude datum moet open zijn (`wijzigbaarUur`, `uren.mjs:102-108`); daarna geldt de hele keuring van URN-02 voor de nieuwe waarden, waarbij de regel zelf niet meetelt voor het dagtotaal (`server.mjs:712`, `uren.mjs:63`). Met `koppel` in het verzoek wordt de taak zo gezet; zonder blijft hij staan, behalve een projecttaak van een ander project (`server.mjs:715-717`). Audit `uur.gewijzigd` (`server.mjs:718`).
- **Gegevens:** schrijft `uur`, `projectstap_uur`, `werk_uur`.
- **Toets:** `toets.mjs:453` (DATA-004 in de kop van het blok).
- **Zekerheid:** `[gecontroleerd]`.

### URN-04 Een uur wissen

- **Wat:** een regel verwijderen; de rit die de Uren-app bij dat uur schreef gaat mee weg.
- **Wie:** als bij URN-03.
- **Waar:** Command (knop Wissen of Ongedaan, `app.js:1090-1093`); de Uren-app via URN-29.
- **Routes:** `DELETE /api/uren/:id?row_version=` (`server.mjs:721-731`).
- **Regels:** `row_version` verplicht en gelijk (`server.mjs:722-725`); niet vergrendeld en week open (`uren.mjs:102-108`). De rit met `agenda_id = 'uur:<id>'` van dezelfde medewerker wordt gewist (`server.mjs:727-728`). De koppelingen aan taak of ticket vervallen via de database (`migraties/1520-uren-per-taak.sql:7`, `migraties/1020-werk.sql:92`); `uur_assistent.uur_id` en `uur.reis_van` worden leeg (`migraties/029-uren-assistent.sql:12`, `migraties/1185-reisrij.sql:11`). Audit `uur.gewist` (`server.mjs:729`).
- **Gegevens:** schrijft `uur`, `rit`.
- **Toets:** `urenapp/toets.mjs:389`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-05 Een uur aan een taak of ticket hangen

- **Wat:** een uur hangt aan hooguit één projecttaak (`PRO-…`) of één ticket (`SER-…`); de Uren-app biedt een keuzelijst per project.
- **Wie:** wie het uur mag schrijven; zonder `werk.gebruiken` alleen een taak of ticket op de eigen naam.
- **Waar:** Uren-app, veld Taak of ticket (`urenapp/urenapp.js:852-861`, `urenapp/urenapp.js:1152`); geen veld in het venster van Command (`app.js:1063`).
- **Routes:** `GET /api/urentaken?project=` (`urenapp/routes.mjs:163-174`); het schrijven loopt via `koppel` in `POST /api/uren` en `PUT /api/uren/:id` (`server.mjs:703-704`, `server.mjs:715-717`).
- **Regels:** `koppelTaak` (`uren.mjs:74-96`): de sleutel is `PRO-` of `SER-` met een nummer van 1 tot 6 cijfers (`uren.mjs:75-77`); de bestaande koppeling gaat eerst weg (`uren.mjs:78-79`); een projecttaak moet bij hetzelfde project horen (`uren.mjs:83-85`); een ticket mag geen soort `taak` zijn en hoort bij hetzelfde project, of heeft geen project en dan geen klant of dezelfde klant (`uren.mjs:89-93`); een ticket is ook via een alias te vinden (`uren.mjs:90`). De lijst toont open taken en tickets en wat in de laatste 14 dagen klaar is, hooguit 200 rijen (`urenapp/routes.mjs:168-173`).
- **Gegevens:** schrijft `projectstap_uur`, `werk_uur`; leest `projectstap`, `werkitem`, `werk_alias`, `project`.
- **Toets:** `urenapp/toets.mjs:854`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-06 Weekstatus en weekoverzicht lezen

- **Wat:** per medewerker en per week de status, de reden of opmerking, wie beoordeelde, het totaal en de normuren.
- **Wie:** iedereen voor zichzelf; met `uur.alle.lezen` voor een ander of voor iedereen.
- **Waar:** Command (`#uren`, `#beoordelen`, Je dag, teller in het menu); Uren-app (Mijn week, Rapport).
- **Routes:** `GET /api/weken?van=&tot=&gebruiker=` (`uren.mjs:789-806`).
- **Regels:** de periode is hooguit 190 dagen (`uren.mjs:791`). `gebruiker=alle` geeft alle actieve gebruikers van wie de rol `uur.eigen` heeft (`uren.mjs:803`). Het totaal is de som van alle regels in die week op het moment van lezen (`uren.mjs:798`); de norm is `gebruiker.uren_week` maal 60 (`uren.mjs:799`).
- **Gegevens:** leest `gebruiker`, `uur_week`, `uur`, `rol_permissie`.
- **Toets:** `toets.mjs:453`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-07 Een week indienen

- **Wat:** de medewerker legt zijn week vast; het scherm stuurt de id's van de regels die het liet zien.
- **Wie:** `uur.eigen` voor de eigen week; `uur.alle.schrijven` voor de week van een ander.
- **Waar:** Command (`indienVenster`, `app.js:1212-1227`); Uren-app (`urenapp/urenapp.js:567-572`).
- **Routes:** `POST /api/indienen` (`uren.mjs:809-823`).
- **Regels:** `week` is een maandag (`uren.mjs:112`). De week wordt voor de transactie vastgezet (`weekSlot`, `uren.mjs:33-38`). Een ingediende of goedgekeurde week geeft 409 (`uren.mjs:813`). De meegestuurde id's moeten precies de regels van die week zijn zonder correctieregels, anders 409 (`uren.mjs:814-815`, `uren.mjs:118-119`). De status, de regels, het totaal en wie indiende gaan in `uur_week`; een eerdere beoordeling en reden worden gewist (`uren.mjs:817-820`). Audit `week.ingediend` (`uren.mjs:821`). De Uren-app biedt indienen pas aan als er regels staan en weigert zolang er nog een uur van die week op het toestel wacht (`urenapp/urenapp.js:624-625`, `urenapp/urenapp.js:568`); Command laat een lege week indienen (`app.js:1225`).
- **Gegevens:** schrijft `uur_week`; leest `uur`.
- **Toets:** `toets.mjs:453` (UREN-001, DATA-003).
- **Zekerheid:** `[gecontroleerd]`.

### URN-08 Een week intrekken of terugsturen

- **Wat:** de medewerker trekt zijn ingediende week in, of een beoordelaar stuurt hem terug met een reden. De week is daarna weer te wijzigen.
- **Wie:** de medewerker zelf met `uur.eigen`; een ander met `uur.goedkeuren`.
- **Waar:** Command (`app.js:743`, `terugstuurVenster` op `app.js:1229-1238`); Uren-app (Intrekken op `urenapp/urenapp.js:573-577`, Terugsturen in Rapport op `urenapp/urenapp.js:1198-1199`).
- **Routes:** `POST /api/terugsturen` (`uren.mjs:839-852`).
- **Regels:** alleen een week met status `ingediend`; een goedgekeurde week geeft 409 (`uren.mjs:846`). Een beoordelaar geeft een reden van hooguit 500 tekens (`uren.mjs:844`); zonder reden van de medewerker zelf wordt de reden `ingetrokken door de medewerker` (`uren.mjs:847`). Voor een stagiair geldt de keurder-regel (`uren.mjs:843`). De status wordt `teruggestuurd` (`uren.mjs:848-849`). Audit `week.ingetrokken` of `week.teruggestuurd` (`uren.mjs:850`).
- **Gegevens:** schrijft `uur_week`.
- **Toets:** `toets.mjs:453`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-09 Een week goedkeuren

- **Wat:** een beoordelaar keurt een ingediende week goed, met een optionele opmerking die de medewerker bij die week ziet. De regels worden vergrendeld en krijgen het tarief van die dag.
- **Wie:** `uur.goedkeuren`; niet de eigen week, behalve de eigenaar; bij een stagiair alleen de eigenaar of de begeleider.
- **Waar:** Command (`app.js:744-747`); Uren-app Rapport, blok Wacht op goedkeuring (`urenapp/urenapp.js:1195-1211`, `urenapp/urenapp.js:1244`).
- **Routes:** `POST /api/goedkeuren` (`uren.mjs:825-836`).
- **Regels:** de opmerking is tekst van hooguit 500 tekens (`uren.mjs:830`). De week moet `ingediend` zijn (`uren.mjs:832`). De regels van nu moeten gelijk zijn aan de ingediende regels, anders 409 (`uren.mjs:833`). `keurGoed` (`uren.mjs:782-786`) zet `vergrendeld`, schrijft `kosttarief_cent` en `verkooptarief_cent` volgens `TARIEF_SQL` (`uren.mjs:123-128`: kost per medewerker, verkoop per project en taak of anders per project, de laatste ingangsdatum op of voor de dag van de regel) en verhoogt `row_version`; de opmerking komt in `uur_week.reden`. Audit `week.goedgekeurd`, met `eigen` bij de eigen week (`uren.mjs:785`).
- **Gegevens:** schrijft `uur`, `uur_week`; leest `tarief`, `gebruiker`, de functies `learning.op_stage` en `learning.urenkeurder`.
- **Toets:** `toets.mjs:453`, `toets.mjs:485` (opmerking), `toets.mjs:497` (eigen week), `toets.mjs:545` (tariefsnapshot, FIN-02).
- **Zekerheid:** `[gecontroleerd]`.

### URN-10 Melding bij een beoordeelde week

- **Wat:** de medewerker krijgt een regel in het belletje als een ander zijn week goedkeurt of terugstuurt; de regel opent die week.
- **Wie:** de medewerker van de week.
- **Waar:** het belletje (`inbox.js`, niet gelezen); de Uren-app opent `#week/<maandag>` (`urenapp/urenapp.js:1675-1681`).
- **Routes:** geen eigen route; een trigger op `uur_week`.
- **Regels:** de trigger loopt na een statuswijziging naar `goedgekeurd` of `teruggestuurd` (`migraties/1105-inbox-breed.sql:24-25`) en meldt alleen als de beoordelaar een ander is dan de medewerker (`migraties/1201-uren-opmerking.sql:6`). De tekst noemt het weeknummer en de status, met `, met een opmerking` als er bij goedkeuren een reden staat; de opmerking zelf staat er niet in (`migraties/1201-uren-opmerking.sql:7-8`).
- **Gegevens:** leest `uur_week`; schrijft via `inbox_meld` (tabel niet onderzocht).
- **Toets:** geen toets gevonden in de gelezen delen `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]` voor de trigger; de werking van `inbox_meld` is niet gelezen.

### URN-11 Een goedgekeurde regel corrigeren

- **Wat:** een beoordelaar geeft het nieuwe totaal van een vergrendelde regel; er komt een correctieregel met het verschil bij en de oorspronkelijke regel blijft staan.
- **Wie:** `uur.goedkeuren`; niet de eigen uren, behalve de eigenaar; bij een stagiair de keurder-regel.
- **Waar:** Command (`correctieVenster`, `app.js:1241-1256`); geen scherm in de Uren-app.
- **Routes:** `POST /api/uren/:id/correctie` (`uren.mjs:855-878`).
- **Regels:** niet op een correctieregel (`uren.mjs:859`); alleen op een vergrendelde regel (`uren.mjs:862`); niet als `uur.factuur` gevuld is (`uren.mjs:863`) of als de regel op een factuurregel staat (`uren.mjs:865`); de nieuwe duur is 0 tot 1440 minuten (`uren.mjs:866`); een reden is verplicht (`uren.mjs:867`); het verschil met het huidige totaal mag niet 0 zijn (`uren.mjs:868-870`). De correctieregel is vergrendeld, heeft `correctie_van`, de notitie `Correctie: <reden>` en de tarieven van de oorspronkelijke regel (`uren.mjs:871-875`). Audit `uur.gecorrigeerd` (`uren.mjs:876`).
- **Gegevens:** schrijft `uur`; leest `factuur_regel`.
- **Toets:** `toets.mjs:518`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-12 Timer

- **Wat:** één lopende timer per medewerker op een project en taak; stoppen schrijft één urenregel op de startdag; weggooien schrijft niets.
- **Wie:** wie een uur voor zichzelf mag schrijven (de keuring van URN-02 loopt bij start en stop).
- **Waar:** Command (`timerVenster` op `app.js:1258-1270`, de timerkaart op `app.js:761-763`); de Uren-app gebruikt de timer via URN-33.
- **Routes:** `GET /api/timer` (`uren.mjs:881-883`), `POST /api/timer` met `actie` `start`, `stop` of `weg` (`uren.mjs:884-910`).
- **Regels:** een tweede start geeft 409 (`uren.mjs:887`, `uren.mjs:891-892`). Start keurt project en taak met `uurInvoer` op de dag van nu in Nederland (`uren.mjs:889`). Stop rekent de echte verstreken seconden, rondt af op minuten met een minimum van 1 (`uren.mjs:899-900`), weigert meer dan 1440 minuten (`uren.mjs:901`), schrijft de regel op de Nederlandse datum van de start met `timer_sec` (`uren.mjs:902-905`) en legt de koppeling met een werkitem vast als de timer die had (`uren.mjs:907`). Audit `timer.gestart`, `timer.weggegooid`, `uur.aangemaakt` met bron `timer` (`uren.mjs:893`, `uren.mjs:898`, `uren.mjs:908`).
- **Gegevens:** schrijft `timer`, `uur`, `werk_uur`.
- **Toets:** `toets.mjs:909` (over middernacht en over de overgang naar wintertijd).
- **Zekerheid:** `[gecontroleerd]`.

### URN-13 Tarieven per uur

- **Wat:** kosttarieven per medewerker en verkooptarieven per project of per project en taak, in centen per uur met een ingangsdatum. Alleen toevoegen.
- **Wie:** lezen met `tarief.lezen`, toevoegen met `tarief.schrijven`.
- **Waar:** Command, scherm Tarieven (`app.js:1607-1645`) en de tab Tarieven onder Instellingen (`app.js:3128`).
- **Routes:** `GET /api/tarieven` (`uren.mjs:913-920`), `POST /api/tarieven` (`uren.mjs:921-932`).
- **Regels:** soort `kost` vraagt een medewerker en geen project of taak; soort `verkoop` vraagt een project en optioneel een taak (`uren.mjs:926-927`). Het bedrag is een tekst van hele centen (`uren.mjs:924`). De database weigert wijzigen en wissen (`migraties/009-uren-week.sql:63`, `migraties/009-uren-week.sql:76`). Audit `tarief.toegevoegd` (`uren.mjs:930`). Het tarief komt pas op een regel bij goedkeuren (URN-09).
- **Gegevens:** schrijft `tarief`; leest `gebruiker`, `project`, `klant`, `taak`.
- **Toets:** `toets.mjs:545`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-14 Overzicht van uren en CSV

- **Wat:** totalen in minuten per klant, project, medewerker en taak, met het factureerbare en het inbegrepen deel; als CSV een regel per uur.
- **Wie:** iedereen zijn eigen uren; met `rapport.alle` alle medewerkers.
- **Waar:** Command, scherm Overzicht (`app.js:1653-1677`); op het portaal stuurt `#overzicht` door naar `/urenapp#rapport` (`app.js:121-122`).
- **Routes:** `GET /api/rapport?van=&tot=` (`server.mjs:732-743`); `GET /api/rapport?van=&tot=&csv` wordt buiten de routetabel afgehandeld (`server.mjs:1624-1633`).
- **Regels:** periode hooguit 400 dagen (`server.mjs:557-561`). De CSV heeft de kolommen Datum, Medewerker, Klant, Project, Taak, Minuten, Uren, Factureerbaar, Kwalificatie, Weekstatus, Notitie en Factuur; met `tarief.lezen` ook de twee tariefkolommen (`server.mjs:1628-1631`).
- **Gegevens:** leest `uur`, `gebruiker`, `project`, `klant`, `taak`.
- **Toets:** `toets.mjs:445` (CSV), `toets.mjs:352`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-15 Beoordelen: de lijst van ingediende weken

- **Wat:** een lijst van de weken die op goedkeuring wachten en de overige weken van de laatste periode, met uren, norm en verschil; een tik opent de week van die medewerker. In het menu staat een teller.
- **Wie:** `uur.goedkeuren` (menu-item, `app.js:249`).
- **Waar:** Command `#beoordelen` (`app.js:1587-1604`); teller (`app.js:343-344`); op het portaal stuurt het door naar `/urenapp#rapport` (`app.js:121-122`).
- **Routes:** `GET /api/weken?gebruiker=alle` (URN-06).
- **Regels:** het scherm vraagt de weken van zeven weken terug tot de maandag van deze week (`app.js:1588-1589`); een eigen week toont de tekst dat een ander goedkeurt, behalve bij de eigenaar (`app.js:1595`). Het Kantoor leest wachtende weken met `teBeoordelen` (`uren.mjs:1058-1061`).
- **Gegevens:** leest `uur_week`, `gebruiker`.
- **Toets:** geen toets van het scherm gevonden; de route zit in `toets.mjs:453`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-16 Uren importeren uit CSV of Excel

- **Wat:** een bestand met uren inlezen in twee stappen: eerst een voorbeeld dat niets schrijft, daarna de import van de geldige nieuwe regels.
- **Wie:** `uur.eigen` of `uur.alle.schrijven` (`urenimport.mjs:192`); voor een ander is `uur.alle.schrijven` nodig (`urenimport.mjs:168`). De knop is verborgen voor de rol stagiair (`app.js:722`).
- **Waar:** Command, knop Importeer op `#uren` (`importVenster`, `app.js:614-643`); er is een sjabloon als CSV (`app.js:613`, `app.js:632`).
- **Routes:** `POST /api/urenvoorbeeld` (`urenimport.mjs:195-199`), `POST /api/urenimport` (`urenimport.mjs:201-216`).
- **Regels:** het bestand komt als base64 en is hooguit 3.000.000 bytes (`urenimport.mjs:20`, `urenimport.mjs:122`); een zip is Excel, de rest CSV in UTF-8 (`urenimport.mjs:123-128`); het oude `.xls` wordt geweigerd (`urenimport.mjs:127`). Hooguit 2000 regels (`urenimport.mjs:19`, `urenimport.mjs:142`). De kopregel is de eerste rij met een datumkolom; Project, Taak en Uren of Minuten zijn verplicht (`urenimport.mjs:136-140`); kolomnamen in het Nederlands of Engels (`urenimport.mjs:91-96`). Project, taak en medewerker worden op exacte naam gezocht zonder verschil in hoofdletters en spaties (`urenimport.mjs:97`, `urenimport.mjs:156-165`); een dubbele projectnaam vraagt de klant (`urenimport.mjs:157-158`). Elke regel gaat door `uurInvoer` (`urenimport.mjs:168`). Een regel die al precies zo bestaat krijgt status `bestaat` en wordt overgeslagen (`urenimport.mjs:169-171`). De 24 uur per dag telt ook de eerdere regels in hetzelfde bestand (`urenimport.mjs:172-178`). Bij de import wordt een regel die intussen niet meer past overgeslagen en gemeld (`urenimport.mjs:207-208`). Het voorbeeld krijgt geen bon in `command_receipt` (`server.mjs:1116`). Het verzoek mag hooguit 4.200.000 bytes zijn (`server.mjs:1621`). Audit per regel `uur.aangemaakt` met bron `import` en één keer `uren.geimporteerd` (`urenimport.mjs:211`, `urenimport.mjs:214`). De xlsx-lezer leest het eerste werkblad en zet een cel met tijdopmaak om naar `u:mm` (`urenimport.mjs:53-88`).
- **Gegevens:** schrijft `uur`; leest `project`, `klant`, `taak`, `project_taak`, `gebruiker`.
- **Toets:** `toets.mjs:2002`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-17 De eigen Google-agenda koppelen en ontkoppelen

- **Wat:** een medewerker geeft het portaal toestemming om zijn eigen agenda te lezen en trekt die weer in. Dezelfde route regelt ook de toestemmingen `gmail`, `potlood` en `verstuur` van andere modules.
- **Wie:** `uur.eigen`; de drie andere soorten alleen met `offerte.schrijven` (`uren.mjs:1009-1011`).
- **Waar:** Command, Instellingen › Persoonlijk (`agendaSectie`, `app.js:1274-1294`, `app.js:3152`); een duwtje op `#uren` (`app.js:821-823`).
- **Routes:** `GET /api/agendakoppeling` (`uren.mjs:996-1000`), `POST /api/agendakoppeling` met `actie` `start`, `auto` of `los` (`uren.mjs:1001-1036`), `GET /api/agendaterug` (`uren.mjs:1038-1053`).
- **Regels:** `start` maakt een PKCE-paar en een `state`, bewaart die in het geheugen van het proces met een geldigheid van 600.000 ms (`uren.mjs:767`, `uren.mjs:1014-1019`) en geeft de URL van Google terug (`uren.mjs:1020`). Op het portaal loopt de terugkeer via `app.dztechnologies.dev` (`uren.mjs:1017`, `uren.mjs:1042`). De terugkomst eist dat de `state` bestaat, niet verlopen is en van dezelfde gebruiker is (`uren.mjs:1044`); de fout gaat als tekst in de omleiding mee (`uren.mjs:1051`). `los` ontkoppelt en zet bij de agenda ook `agenda_auto` uit (`uren.mjs:1032-1033`). Audit `<soort>.gekoppeld` en `<soort>.ontkoppeld` (`uren.mjs:1047`, `uren.mjs:1034`).
- **Gegevens:** schrijft `gebruiker.agenda_auto`; het token staat buiten de database (`migraties/010-agenda-per-persoon.sql:1`).
- **Toets:** `toets.mjs:1029`.
- **Zekerheid:** `[gecontroleerd]` voor de routes; wat `koppel` doet (`agenda.mjs`) is niet gelezen.

### URN-18 Agendasuggesties lezen

- **Wat:** de afspraken uit de eigen gekoppelde agenda als suggestie voor uren, met een voorstel voor project en taak.
- **Wie:** de ingelogde gebruiker, alleen zijn eigen agenda.
- **Waar:** Command `#uren` (lijst en raster, `app.js:665`, `app.js:697-705`, `app.js:794-798`); Je dag en Home met `?werktijd=1` (`app.js:1312`, `app.js:7876`).
- **Routes:** `GET /api/agenda?van=&tot=&werktijd=` (`uren.mjs:935-946`).
- **Regels:** de periode is hooguit 31 dagen (`uren.mjs:408`). De agenda telt alleen als het e-mailadres van de agenda dat van de gebruiker is (`uren.mjs:415`). Weg vallen: afgezegd, zonder begin- of eindtijd, de soorten `fromGmail`, `workingLocation`, `outOfOffice` en `focusTime`, door hemzelf afgewezen, een privétitel volgens `PRIVE`, een werkblok of potlood van DZT Mail (`uren.mjs:144-148`, `uren.mjs:135`); een afspraak waarvan de beschrijving zegt dat hij niet aanwezig is (`nietBij`, `uren.mjs:441-445`, `uren.mjs:416`); reistijd binnen 30 minuten voor of na sport (`uren.mjs:425-429`, `uren.mjs:434`); een duur van 0 of meer dan 1440 minuten (`uren.mjs:155`). Een suggestie krijgt `onzeker` bij een titel die met HOLD of onder voorbehoud begint, bij een als vrij getoonde afspraak of bij een eigen antwoord misschien (`uren.mjs:153`). Een suggestie krijgt `fysiek` bij een echte plaats die geen reisblok is (`uren.mjs:136-141`, `uren.mjs:154`). Met `werktijd=1` gelden ook de filters van `werktijd` (`uren.mjs:567-573`) en komt het id van de voorbereidingsnotitie mee (`uren.mjs:942-945`).
- **Gegevens:** leest de Google-agenda via de meegegeven functie `agenda`; leest `notitie`; voor het voorstel zie URN-19.
- **Toets:** `toets.mjs:933`, `toets.mjs:1263-1273`.
- **Zekerheid:** `[gecontroleerd]`; de regels `PRIVESPORT` en `isReisinfo` staan in niet gelezen bestanden.

### URN-19 Project- en taakvoorstel bij een titel

- **Wat:** bij een afspraak, een ticket of een losse titel stelt het systeem een project en een taak voor, met `zeker` (waar of niet waar) en een tot drie kandidaten. Een regel, geen model.
- **Wie:** geen eigen recht; werkt op de eigen uren van de gebruiker.
- **Waar:** geen scherm; onderdeel van URN-18, URN-20, URN-21, URN-22 en URN-25. `projectUitTitel` wordt ook door Notities en Wispr gebruikt.
- **Routes:** geen eigen route. Functies: `projectVoorstellen` (`uren.mjs:231-404`), `projectUitTitel` (`uren.mjs:217-227`), `patroon` (`uren.mjs:180-184`), `kaleTitel` (`uren.mjs:211`).
- **Regels:** bronnen zijn de eigen uren met een notitie van de laatste 180 dagen, hooguit 3000 (`uren.mjs:236-238`), het gebruik per project en taak (`uren.mjs:240-244`), de actieve klanten (`uren.mjs:245`) en de namen van het team (`uren.mjs:246-249`). De volgorde: een vaste regel voor de training en de reistijd van één met name genoemde klant (`uren.mjs:295-302`, namen niet overgenomen); dezelfde titel eerder geboekt, zeker alleen bij precies dezelfde titel en steeds hetzelfde project (`uren.mjs:303-310`); een geleerd patroon uit wat hij zelf koos, zeker vanaf twee keer (`uren.mjs:258-268`, `uren.mjs:311-316`); een trefwoord in de titel dat een taaknaam geeft (`uren.mjs:163-170`, `uren.mjs:317-320`); het eigen project met een vaste naam (`uren.mjs:321-326`); de klant via de deelnemers of via de klantnaam in de titel (`uren.mjs:327-334`); een klant zonder project wordt de taak sales op het eigen bedrijf (`uren.mjs:335-343`); kernwoorden van een projectnaam in de titel (`uren.mjs:344-356`); de projecten van de klant (`uren.mjs:357-362`); een kenmerkend woord dat in precies één projectnaam staat (`uren.mjs:363-370`); een interne taak op het eigen bedrijf (`uren.mjs:371-375`); een afkorting in hoofdletters die in precies één projectnaam staat (`uren.mjs:376-382`); de laatste keuze op een wisselend patroon (`uren.mjs:383-384`). Reistijd krijgt alleen de taak `travel hours`, op het project van de afspraak ernaast binnen een uur of anders op het eigen bedrijf (`uren.mjs:285-288`, `uren.mjs:387-403`, `uren.mjs:229`). Nooit zeker: reistijd, een onzekere afspraak en een afspraak waar volgens de tekst anderen uit het team staan (`uren.mjs:250-257`, `uren.mjs:390`). Het eigen bedrijf wordt herkend aan de klantnaam (`uren.mjs:230`, `uren.mjs:274`).
- **Gegevens:** leest `uur`, `project`, `project_taak`, `taak`, `klant`, `gebruiker`.
- **Toets:** `toets.mjs:1117`, `toets.mjs:942`.
- **Zekerheid:** `[gecontroleerd]`; `klantVan` uit `dag/voorbereiding.mjs` is niet gelezen.

### URN-20 Agenda overnemen op eigen klik

- **Wat:** de zekere afspraken van een periode in één keer als uren schrijven; de rest blijft suggestie met de reden.
- **Wie:** `uur.eigen`, alleen de eigen agenda.
- **Waar:** Command `#uren`, knop Agenda overnemen (`app.js:749-757`).
- **Routes:** `POST /api/agenda` (`uren.mjs:947-952`); functie `neemAgendaOver` (`uren.mjs:527-555`).
- **Regels:** zonder gekoppelde agenda 409 (`uren.mjs:950`). Na de filters van `werktijd` (`uren.mjs:532`) wordt per afspraak overgeslagen met een reden: al geboekt als de titel in een notitie op die dag staat (`uren.mjs:539`), geen projectvoorstel (`uren.mjs:540`), twijfel (`uren.mjs:541`), overlap met een eerdere afspraak op die dag (`uren.mjs:537`, `uren.mjs:542`), of een geweigerde keuring (`uren.mjs:552`). De notitie wordt `<titel> — uit agenda` (`uren.mjs:545`). Op eigen klik blijft `bron` leeg (`uren.mjs:548`). Audit `uur.aangemaakt` met de bron en de soort voorstel (`uren.mjs:549`).
- **Gegevens:** schrijft `uur`.
- **Toets:** `toets.mjs:983`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-21 Agenda automatisch overnemen per medewerker

- **Wat:** wie dat zelf aanzet, krijgt elke dag de zekere afspraken van de voorgaande dagen automatisch als uren, herkenbaar aan de bron `agenda-automatisch`.
- **Wie:** een actieve gebruiker met `agenda_auto` aan en `uur.eigen`; aanzetten vraagt een gekoppelde agenda (`uren.mjs:1024`).
- **Waar:** de vink Elke ochtend automatisch overnemen in Command (`app.js:1285-1288`); verder geen scherm.
- **Routes:** `POST /api/agendakoppeling` met `actie: 'auto'` (`uren.mjs:1022-1031`); de taak `agenda-automaat` (`server.mjs:2386-2391`); functie `agendaAutomaat` (`uren.mjs:734-764`).
- **Regels:** aanzetten legt de zeven dagen voor vandaag vast als gedaan (`uren.mjs:1027-1028`). De taak draait niet voor 06:00 Nederlandse tijd (`server.mjs:2387`). Per medewerker gaat de automaat de laatste drie dagen langs, oudste eerst (`uren.mjs:734`, `uren.mjs:745-746`); een dag die al in `agenda_auto_run` staat wordt overgeslagen (`uren.mjs:749-751`); is de agenda niet meer gekoppeld, dan wordt niets vastgelegd (`uren.mjs:753`); een fout draait die dag terug (`uren.mjs:757-759`). Staat `uren.automatisch` aan, dan slaat deze automaat de eigenaar over (`uren.mjs:735-736`, `uren.mjs:744`). Het schrijven zelf is `neemAgendaOver` met bron `agenda-automatisch` (`uren.mjs:752`, `uren.mjs:548`). Audit `agenda.auto_aan` en `agenda.auto_uit` (`uren.mjs:1029`).
- **Gegevens:** schrijft `agenda_auto_run`, `uur`, `gebruiker.agenda_auto`; leest `gebruiker`, `rol_permissie`, `gebruiker_uit`.
- **Toets:** `toets.mjs:1067`, `toets.mjs:1075`, `toets.mjs:1287`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-22 Urenvoorstellen per dag of periode

- **Wat:** een lijst voorstellen voor uren: afspraken uit de agenda, voor één dag ook werk zonder tijd uit de eigen mail en uit tickets, de afgevinkte taken uit het dagplan van Learning en (achter een vlag) een reisvraag.
- **Wie:** `uur.eigen`.
- **Waar:** Command: de strook in het urenvenster (`app.js:1017-1037`), het blad met alle voorstellen (`urenSheet`, `app.js:1133-1209`), de vragen op Open (`app.js:7749`); Uren-app: Te bevestigen en de tijdlijn (URN-27, URN-31).
- **Routes:** `GET /api/urenvoorstel?datum=` of `?van=&tot=`, met `vragen`, `geboekt` en `reizen` (`uren.mjs:958-966`); functie `urenVoorstellen` (`uren.mjs:576-621`).
- **Regels:** zonder agenda en zonder dagplan is het antwoord `gekoppeld: false` (`uren.mjs:603`, `uren.mjs:964`). Agendavoorstellen gaan door `werktijd`: geen sport, geen titel uit `NOOIT_UREN`, reisinformatie alleen als hij zeker is, zonder voorstel alleen binnen de tijd tot 18:00 (`uren.mjs:567-573`, `uren.mjs:174`). Werk zonder tijd geldt alleen voor één dag (`uren.mjs:606`, `uren.mjs:962`): per klant de eerste uitgaande mail van die dag uit de eigen mailbox in een gesprek dat niet privé is (`uren.mjs:652-666`) en elk ticket met een statuswijziging of reactie van hem op die dag (`uren.mjs:668-675`), elk 30 minuten, nooit zeker en alleen met een projectvoorstel (`uren.mjs:574`, `uren.mjs:677-678`). Het dagplan geeft per afgevinkte taak een voorstel dat nooit zeker is (`uren.mjs:628-644`). Weg vallen: wat is weggeveegd, wat de assistent schreef en daarna is gewist (`uren.mjs:610-611`) en wat al geboekt is (de titel in een notitie op die dag, `uren.mjs:612`). Met `geboekt` blijft een geboekte afspraak erin met `geboekt: true` (`uren.mjs:616`). Met `vragen` komen alleen de voorstellen die niet zeker zijn en een tijd en een voorstel hebben (`uren.mjs:965`). Elk voorstel met een project krijgt de klantnaam (`uren.mjs:618-620`).
- **Gegevens:** leest `uur`, `uur_assistent`, `project`, `klant`, `mail_messages`, `mailboxes`, `mailbox_grants`, `app_users`, `mail_weging`, de functie `learning.dagplan_af`.
- **Toets:** `toets.mjs:1198`; `urenapp/toets.mjs:191`, `urenapp/toets.mjs:196`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-23 Een voorstel wegvegen

- **Wat:** de medewerker zegt nee op een voorstel; het komt daarna niet meer terug.
- **Wie:** `uur.eigen`.
- **Waar:** Command (`app.js:1178-1181`, `app.js:1116`); Uren-app (`urenapp/urenapp.js:396-399`, `urenapp/urenapp.js:1138`).
- **Routes:** `POST /api/urenvoorstel` met `nee` en `datum` (`uren.mjs:988-992`).
- **Regels:** de sleutel begint met `agenda:`, `mail:`, `linear:`, `dagplan:` of `reis:` (`uren.mjs:988`). Het antwoord `nee` gaat in `uur_assistent`; een bestaand antwoord wordt overschreven (`uren.mjs:989-990`). Audit `uurvoorstel.nee` (`uren.mjs:991`). De Uren-app veegt na Opslaan van een aangepast voorstel het voorstel zelf weg met dezelfde route (`urenapp/urenapp.js:1138`).
- **Gegevens:** schrijft `uur_assistent`.
- **Toets:** `toets.mjs:1198`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-24 De reisvraag uit de agenda (achter een vlag)

- **Wat:** een vlucht heen en een vlucht terug met een klantafspraak ertussen worden één vraag; Ja schrijft per dag een regel op het klantproject.
- **Wie:** `uur.eigen`; alleen als de vlag `uren.reisvraag` aan staat.
- **Waar:** Command: de strook en `reisVenster` (`app.js:1029`, `app.js:1104-1125`) en Open (`app.js:7749`); de Uren-app vraagt hem niet (`uren.mjs:961`).
- **Routes:** `GET /api/urenvoorstel` met `vragen` of `reizen` (`uren.mjs:962-963`); `POST /api/urenvoorstel` met `ja` (`uren.mjs:971-987`); functie `reisHerkennen` (`uren.mjs:467-521`).
- **Regels:** met de vlag uit draait de herkenning niet (`uren.mjs:413`, `uren.mjs:423`). Met de vlag aan leest de agenda 14 dagen ruimer (`uren.mjs:413-414`, `uren.mjs:434`). Vluchten worden per twee gepaard; bij minder dan twee of een oneven aantal komt er niets (`uren.mjs:477`, `uren.mjs:485-486`); een paar met meer dan 14 dagen ertussen telt niet (`uren.mjs:461`, `uren.mjs:487`); zonder klantafspraak ertussen of zonder taak `travel hours` op dat project komt er geen vraag (`uren.mjs:488-496`). De vraag is nooit zeker en staat van de terugkomdag tot zeven dagen daarna (`uren.mjs:431`, `uren.mjs:434`, `uren.mjs:597-598`); geen vraag als hij zelf al een uur op dat project in die dagen schreef (`uren.mjs:592-594`). Ja rekent de reis opnieuw uit, legt het antwoord `auto` vast (een tweede Ja geeft 409) en schrijft de dagen met bron `assistent` (`uren.mjs:973-986`).
- **Gegevens:** schrijft `uur`, `uur_assistent`; leest `project`, `klant`, `project_taak`, `taak`.
- **Toets:** `toets.mjs:1295-1396` met de agenda uit `toets-uren-reis-agenda.mjs`.
- **Zekerheid:** `[gecontroleerd]` voor de code; of de vlag in productie aan staat is `[onbekend]`. De beginwaarde is uit (`migraties/1155-uren-reisvraag.sql:5-6`).

### URN-25 De assistent schrijft zekere uren voor de eigenaar

- **Wat:** elk uur schrijft het systeem de zekere agendavoorstellen van gisteren en eerder deze week in de open week van de eigenaar, met bron `assistent`. Met de vlag uit draait dezelfde ronde en wordt hij teruggedraaid.
- **Wie:** alleen het account van de eigenaar, met `uur.eigen` (`uren.mjs:694-698`).
- **Waar:** geen scherm; de regels zijn in Command herkenbaar aan de tag assistent en de knop Ongedaan (`app.js:708`, `app.js:913`, `app.js:1091-1093`).
- **Routes:** geen route; de taak `uren-automaat` (`server.mjs:2393-2398`); functie `urenAutomaat` (`uren.mjs:691-727`).
- **Regels:** de taak draait niet voor 06:00 Nederlandse tijd (`server.mjs:2394`). De periode loopt van de maandag van deze week tot en met gisteren (`uren.mjs:699`). Alleen voorstellen met een tijd die zeker zijn en een project hebben (`uren.mjs:709`); overgeslagen bij overlap op de dag, bij een dag die de andere automaat al deed, of bij een zelf geboekt uur op hetzelfde project die dag (`uren.mjs:705-707`, `uren.mjs:712`). Elk voorstel hooguit één keer via `uur_assistent` met antwoord `auto` (`uren.mjs:715-716`). Een geweigerde keuring telt als overgeslagen (`uren.mjs:722`). Met de vlag `uren.automatisch` uit eindigt de transactie met `ROLLBACK` en geeft de ronde de stand `schaduw` met de tellingen (`uren.mjs:693`, `uren.mjs:700`, `uren.mjs:724`). Audit `uur.aangemaakt` met bron `assistent` (`uren.mjs:720`).
- **Gegevens:** schrijft `uur`, `uur_assistent`; leest `gebruiker`, `rol_permissie`, `gebruiker_uit`, `agenda_auto_run`.
- **Toets:** `toets.mjs:1219`, `toets.mjs:1223`.
- **Zekerheid:** `[gecontroleerd]`; de stand van de vlag in productie is `[onbekend]`.

### URN-26 De Uren-app als eigen schil

- **Wat:** een losse app met de schermen Mijn week, Rapport en Instellingen. Daarbij komen Ritten en bonnen, Ritten nalopen en Verlof uit andere modules. Te zetten op het beginscherm.
- **Wie:** iedere ingelogde gebruiker; zonder `uur.eigen` opent Rapport en zijn Mijn week en Instellingen verborgen (`urenapp/urenapp.js:1710`, `urenapp/urenapp.js:1715`).
- **Waar:** `/urenapp` op elke host; op `uren.dztechnologies.dev` is `/` de Uren-app (`server.mjs:1583`); op het portaal hoort `/urenapp` bij de schil (`server.mjs:268`).
- **Routes:** statisch: `/urenapp`, `/urenapp.js`, `/urenapp-logica.js`, `/uren-offline.js`, `/uren-sw.js`, `/urenapp.webmanifest` (`server.mjs:1215-1218`); start met `GET /api/ik`, `GET /api/lijsten` en `GET /api/urenoffline` (`urenapp/urenapp.js:1687`).
- **Regels:** op de host `uren.` bestaan alleen `UREN_PAD` en `UREN_SCHIL` (`server.mjs:239-242`, `server.mjs:1336`). Het scherm volgt de hash `#week/<datum>`, `#ritten`, `#ritnalopen`, `#rapport` en `#verlof` (`urenapp/urenapp.js:1676-1684`, `urenapp/urenapp.js:1629-1631`). Een nieuw getekend scherm vervangt een ouder dat nog onderweg is (`tekenNr`, `urenapp/urenapp.js:1648-1656`). Terug in beeld op een nieuwe dag laadt de app opnieuw, nooit met een open venster; na een half uur weg vraagt hij `GET /api/ik` en toont hij bij 401 een kaart Aanmelding verlopen (`urenapp/logica.js:174-177`, `urenapp/urenapp.js:1660-1674`). Een venster met gewijzigde invoer vraagt bij sluiten of de invoer weg mag (`urenapp/urenapp.js:142-157`). De dag van vandaag is de dag in Nederland (`urenapp/urenapp.js:89-91`).
- **Gegevens:** geen eigen tabellen.
- **Toets:** `urenapp/toets.mjs:45`, `urenapp/toets.mjs:344`.
- **Zekerheid:** `[gecontroleerd]`; `dzt-schil.js` en `inbox.js` zijn niet gelezen.

### URN-27 Mijn week: het weekbeeld

- **Wat:** bovenaan de uren van vandaag en de week tegen het doel, een vorm van de laatste vijf werkdagen, de week als strip en als agenda met de dagen als kolommen (geschreven uren en voorstellen op hun tijd), meldingen over lege dagen en een niet ingediende vorige week.
- **Wie:** `uur.eigen` voor schrijven; de week is alleen te bewerken als hij niet ingediend of goedgekeurd is (`urenapp/urenapp.js:312`).
- **Waar:** Uren-app, scherm Mijn week (`toonWeek`, `urenapp/urenapp.js:278-647`).
- **Routes:** leest `GET /api/uren`, `GET /api/weken`, `GET /api/urenvoorstel?geboekt=1`, `GET /api/urenkopie`, `GET /api/urenbij`, `GET /api/urenreis` en uit andere modules `GET /api/ritten`, `GET /api/mijnvertrekadres`, `GET /api/verlof`, `GET /api/declaraties` (`urenapp/urenapp.js:287-302`).
- **Regels:** een lege dag is een werkdag tot en met vandaag zonder uren, geen feestdag, niet voor de startdatum uit Learning en geen goedgekeurde hele vakantiedag (`urenapp/logica.js:46-48`, `urenapp/urenapp.js:325-327`, `server.mjs:678`). De week heet compleet als hij open is, geen lege dagen heeft, iets bevat en het vrijdag of later is (`urenapp/logica.js:50-53`). Het doel is de norm min het goedgekeurde verlof van die week (`urenapp/urenapp.js:558-559`). Zonder norm rekent het scherm met 2400 minuten per week voor de dagnorm (`urenapp/urenapp.js:582`). Een uur heeft geen eigen tijd: een uur met `van–tot` vooraan in de notitie staat op die tijd, een uur uit de agenda krijgt de tijd van zijn afspraak, de rest staat in de strook zonder tijd (`urenapp/logica.js:103-117`, `urenapp/logica.js:198-203`, `urenapp/urenapp.js:422`). Overlap komt naast elkaar (`urenapp/logica.js:88-95`). De kaart over de vorige week verschijnt als die week `concept` of `teruggestuurd` is en uren bevat (`urenapp/urenapp.js:563-565`). De prikkels van het Seizoen komen uit `UrenLogica.prikkels` (`urenapp/logica.js:73-81`).
- **Gegevens:** via de genoemde routes.
- **Toets:** `urenapp/toets.mjs:219`, `urenapp/toets.mjs:255`, `urenapp/toets.mjs:272`, `urenapp/toets.mjs:280`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-28 Een stuk schrijven of aanpassen in de Uren-app

- **Wat:** één stuk van de dag in één keer: waar (kantoor, klant, thuis, beurs of reis), project en taak, duur of van–tot, wat gedaan, taak of ticket en bij een plek de rit met bestemming, vervoer en km. Aanpassen vervangt het oude stuk.
- **Wie:** `uur.eigen` voor het uur (altijd het eigen uur, `urenapp/routes.mjs:81`); de rit alleen met `rit.eigen` (`urenapp/routes.mjs:85`).
- **Waar:** Uren-app, `stukVenster` (`urenapp/urenapp.js:761-1175`).
- **Routes:** `POST /api/urenstuk` (`urenapp/routes.mjs:112-160`); binnen dezelfde transactie roept de route `POST /api/uren`, `POST /api/ritten` en bij vervangen `DELETE /api/uren/:id` aan (`urenapp/routes.mjs:44`, `urenapp/routes.mjs:82-86`).
- **Regels:** `waar` is leeg, `kantoor`, `klant` of `thuis` (`urenapp/routes.mjs:75`); thuis heeft geen km (`urenapp/routes.mjs:76`); `beurs` kan alleen bij een klant en zet `rit.doel` (`urenapp/routes.mjs:80`, `urenapp/routes.mjs:87`); het scherm stuurt Reis en Beurs als `waar: 'klant'` (`urenapp/urenapp.js:1124`, `urenapp/urenapp.js:1128`). De rit krijgt `agenda_id = 'uur:<id>'`, bestemming `Thuis`, `Kantoor` of de ingevulde plek en bij thuis vervoer `geen` (`urenapp/routes.mjs:84-86`). Met `voorstel` in het verzoek wordt eerst de week vastgezet en komt er geen uur als de titel al in een notitie op die dag staat of het voorstel al is beantwoord (409, `urenapp/routes.mjs:119-127`). Met `vervang` (id en `row_version`) moet het oude uur van de gebruiker zelf zijn (`urenapp/routes.mjs:138-139`); het oude uur wordt gewist en een nieuw geschreven (`urenapp/routes.mjs:148-150`); de kwalificatie blijft als project en taak gelijk blijven (`urenapp/routes.mjs:140`); zonder `koppel` in het verzoek gaat de oude koppeling aan ticket of taak mee, de taak alleen bij hetzelfde project (`urenapp/routes.mjs:132-135`, `urenapp/routes.mjs:157-158`); zonder `reis` blijven het reisuur en de soort reis bij het stuk (`urenapp/routes.mjs:151-154`); zonder `beurs` blijft het doel van de rit (`urenapp/routes.mjs:156`). De duur leest het scherm met `UrenLogica.duur` (`urenapp/logica.js:11-25`); van–tot zet de tijden vooraan in de notitie (`urenapp/urenapp.js:1126`, `urenapp/logica.js:193-196`). De km komen als voorstel uit een eerdere rit of uit de routeberekening (`urenapp/logica.js:135-140`, `urenapp/urenapp.js:1022-1052`).
- **Gegevens:** schrijft `uur`, `rit`, `werk_uur`, `projectstap_uur`; leest `uur_assistent`.
- **Toets:** `urenapp/toets.mjs:108`, `urenapp/toets.mjs:170`, `urenapp/toets.mjs:584` (beurs), `urenapp/toets.mjs:312-327` (km).
- **Zekerheid:** `[gecontroleerd]`; de keuring van `POST /api/ritten` staat in `ritten.mjs` en is niet gelezen.

### URN-29 Een stuk weghalen in de Uren-app

- **Wat:** het uur, zijn rit en het reisuur dat erbij hoort verdwijnen samen.
- **Wie:** als bij URN-04, alleen op de eigen regels (het reisuur wordt op de eigen gebruiker gezocht, `urenapp/routes.mjs:55`).
- **Waar:** Uren-app, knop Weghalen in het stukvenster met een vraag vooraf (`urenapp/urenapp.js:1155-1162`).
- **Routes:** `DELETE /api/urenstuk/:id?row_version=` (`urenapp/routes.mjs:192-199`).
- **Regels:** `row_version` verplicht (`urenapp/routes.mjs:193-194`). Eerst gaan de reisuren met `reis_van` gelijk aan dit uur weg, dan het uur zelf via `DELETE /api/uren/:id` (`urenapp/routes.mjs:196-197`, `urenapp/routes.mjs:43-45`).
- **Gegevens:** schrijft `uur`, `rit`.
- **Toets:** `urenapp/toets.mjs:389`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-30 Zoals gisteren en Zoals vorige keer

- **Wat:** de stukken van de laatste dag met uren lezen en met één tik naar een lege dag kopiëren, of als startpunt in het formulier gebruiken.
- **Wie:** de eigen gegevens; het schrijven vraagt wat URN-28 vraagt.
- **Waar:** Uren-app: knop op een lege dag (`urenapp/urenapp.js:401-412`) en chips in het stukvenster (`urenapp/urenapp.js:797`, `urenapp/urenapp.js:1143-1144`); Command leest alleen de lijst voor chips (`app.js:1038-1048`).
- **Routes:** `GET /api/urenkopie?voor=` (`urenapp/routes.mjs:176`), `POST /api/urenkopie` (`urenapp/routes.mjs:177-191`); functie `laatsteDag` (`urenapp/routes.mjs:97-109`).
- **Regels:** de laatste dag ligt hooguit 31 dagen voor de gevraagde datum (`urenapp/routes.mjs:98`). Kopiëren zet eerst de week vast en weigert als er op de doeldag al iets staat (409, `urenapp/routes.mjs:179-180`); de brondag moet de laatste dag met uren zijn (`urenapp/routes.mjs:181-182`). Een reis heen en terug gaat mee met zijn reisuur, geen reis blijft geen reis, een dag met alleen heen, hotel of terug komt over zonder km en zonder soort (`urenapp/routes.mjs:185-189`). Met de reisrij aan is een gekoppeld reisuur geen eigen stuk (`urenapp/routes.mjs:105-108`).
- **Gegevens:** leest `uur`, `rit`; schrijft via URN-28.
- **Toets:** `urenapp/toets.mjs:165`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-31 Ja, Aanpassen of Nee op een voorstel in de Uren-app

- **Wat:** elk voorstel van de week staat bij Te bevestigen en op de tijdlijn; Ja schrijft het stuk in één tik, Aanpassen opent het formulier, Nee veegt het weg. Bij een afspraak op een plek rekent het scherm de reis ervoor en erna.
- **Wie:** `uur.eigen`; de reis rond een afspraak alleen met de reisrij aan en `rit.eigen` (`urenapp/urenapp.js:337`).
- **Waar:** Uren-app (`voorstelRij` op `urenapp/urenapp.js:364-400`, `voorstelVenster` op `urenapp/urenapp.js:440-442`, Te bevestigen op `urenapp/urenapp.js:527-534`).
- **Routes:** `POST /api/urenstuk` met `voorstel` (URN-28), `POST /api/urenvoorstel` met `nee` (URN-23), `GET /api/ritafstand` (module Ritten).
- **Regels:** Ja is uit zonder projectvoorstel (`urenapp/urenapp.js:371`). Bij een fysieke afspraak wordt het stuk een klantstuk met de eerste regel van de plek als bestemming en de km van een eerdere rit of van de route (`urenapp/urenapp.js:367-374`). De reis rond de afspraak (`reisVan`, `urenapp/urenapp.js:345-362`): alleen als het project een taak `travel hours` heeft en de afspraak zelf geen reisuur is; de reistijd is de eigen laatste tijd naar die plek of anders de route (`urenapp/logica.js:265-273`), verdeeld over heen en terug (`urenapp/logica.js:208-212`); geen km en geen reisuur als er die dag al naar die plek is gereisd; geen reisuur als er die dag al een los reisuur staat (`urenapp/urenapp.js:352-361`).
- **Gegevens:** via de genoemde routes.
- **Toets:** `urenapp/toets.mjs:297`, `urenapp/toets.mjs:849`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-32 Zeg het

- **Wat:** de medewerker typt of spreekt één zin; een taalmodel zet die om in voorstellen (dag, waar, project, duur, wat, km). Er wordt niets geschreven tot hij per voorstel Ja tikt.
- **Wie:** `uur.eigen`, niet het agent-account (`urenapp/routes.mjs:285`).
- **Waar:** Uren-app, knop Zeg het op de held-kaart (`zegVenster`, `urenapp/urenapp.js:1280-1307`; microfoon via de spraakherkenning van de browser, `urenapp/urenapp.js:1255-1270`).
- **Routes:** `POST /api/urenzeg` (`urenapp/routes.mjs:284-305`).
- **Regels:** de tekst is 3 tot 600 tekens (`urenapp/routes.mjs:286`). Zonder model 503 (`urenapp/routes.mjs:287`); het model is ingesteld als `haiku` met een wachttijd van 90 seconden en is er niet als `UREN_PG` gezet is (`server.mjs:949`). Hooguit 30 vragen per persoon per dag, geteld in het geheugen van het proces (`urenapp/routes.mjs:289-291`). Het model krijgt de zin, de dag van vandaag en de lijst actieve projecten met klantnaam, hooguit 300 (`urenapp/zeg.mjs:13-21`, `urenapp/routes.mjs:292-293`). De keuring (`keurZeg`, `urenapp/zeg.mjs:27-40`): hooguit 8 stukken, alleen een project uit de lijst, een dag van 14 dagen terug tot en met vandaag, een duur van 1 tot 960 minuten, km van 0 tot 2000; wat niet klopt valt weg. De taak is de laatst gebruikte op dat project of anders de eerste actieve (`urenapp/routes.mjs:300-303`). De client wacht tot 100 seconden (`urenapp/urenapp.js:1300`).
- **Gegevens:** leest `project`, `klant`, `project_taak`, `uur`.
- **Toets:** `urenapp/toets.mjs:349`.
- **Zekerheid:** `[gecontroleerd]`; `vraagClaudeCli` is niet gelezen.

### URN-33 Ik ben bij… en Klaar

- **Wat:** de medewerker start de tijd met waar hij is en op welk project; Klaar stopt de tijd en schrijft het uur en de rit in één keer; Weggooien schrijft niets.
- **Wie:** wie een eigen uur mag schrijven; de rit alleen met `rit.eigen`.
- **Waar:** Uren-app, held-kaart (`heldActies` op `urenapp/urenapp.js:1310-1320`, `bijVenster` op `urenapp/urenapp.js:1323-1359`, `klaarVenster` op `urenapp/urenapp.js:1362-1464`).
- **Routes:** `GET /api/urenbij` (`urenapp/routes.mjs:308-309`), `POST /api/urenbij` (`urenapp/routes.mjs:310-316`), `POST /api/urenklaar` (`urenapp/routes.mjs:317-334`); Weggooien via `POST /api/timer` met `actie: 'weg'` (`urenapp/urenapp.js:1461`).
- **Regels:** starten is de timer van URN-12 met daarna `timer.plek` (waar en bij een klant de bestemming, `urenapp/routes.mjs:313-314`). Klaar zonder lopende timer geeft 404 (`urenapp/routes.mjs:318-319`); km is 1 tot 20000 hectometer (`urenapp/routes.mjs:320`); de notitie mag bij Klaar nog worden gezet (`urenapp/routes.mjs:322`); daarna stopt de timer en komt bij een plek de rit erbij, zonder km bij thuis (`urenapp/routes.mjs:323-327`); met `reis` volgt de reisrij (`urenapp/routes.mjs:328-332`). Het scherm stelt de plek van de afspraak van nu voor als die bij dezelfde klant hoort (`urenapp/logica.js:145-149`, `urenapp/urenapp.js:1324`) en vraagt het vervoer als er nog geen eerdere rit is (`urenapp/urenapp.js:1364-1366`, `urenapp/urenapp.js:1442`).
- **Gegevens:** schrijft `timer`, `uur`, `rit`.
- **Toets:** `urenapp/toets.mjs:358`, `urenapp/toets.mjs:365`, `urenapp/toets.mjs:333`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-34 De reisrij: soort reis en reisuur bij een klantuur (achter een vlag)

- **Wat:** bij een stuk bij een klant kiest de medewerker de soort reis (heen en terug, alleen heen, vanuit hotel naar huis, vanuit hotel nog een nacht, geen reis). De reistijd wordt een eigen uur op de taak `travel hours` van hetzelfde project, gekoppeld aan het klantuur.
- **Wie:** `uur.eigen` en `rit.eigen`; met `uren.reisrij` aan en `uren.reisrij.team` uit alleen de eigenaar (`urenapp/routes.mjs:50`).
- **Waar:** Uren-app: de rij Reis in het stukvenster en in Klaar (`urenapp/urenapp.js:723-756`, `urenapp/urenapp.js:886-991`, `urenapp/urenapp.js:1378-1407`).
- **Routes:** `GET /api/urenreis?van=` (`urenapp/routes.mjs:342-368`); het schrijven zit in `POST /api/urenstuk` en `POST /api/urenklaar` via `schrijfReis` (`urenapp/routes.mjs:57-71`).
- **Regels:** `schrijfReis`: 403 als de reisrij niet aan staat (`urenapp/routes.mjs:58`); de soort is `retour`, `heen`, `terug`, `hotel` of `geen` (`urenapp/routes.mjs:37`, `urenapp/routes.mjs:59`); de reistijd is 1 tot 1440 minuten of leeg (`urenapp/routes.mjs:60`); geen reis betekent geen reistijd en geen km (`urenapp/routes.mjs:61`, `urenapp/routes.mjs:91`); er moet een rit zijn (`urenapp/routes.mjs:62`); de soort komt op `rit.reis` (`urenapp/routes.mjs:63`); met een reistijd moet het project een actieve taak `travel hours` hebben (`urenapp/routes.mjs:53-54`, `urenapp/routes.mjs:65-66`); het reisuur krijgt de notitie `Reistijd <plek> (<soort>)` en `reis_van` (`urenapp/routes.mjs:67-69`). De leesroute geeft met de vlag uit `aan: false` (`urenapp/routes.mjs:346`) en anders: de ritten met een soort reis rond die week, per project de plek van de laatste rit (nooit een beurs), per plek de km vanuit het hotel en de laatste reistijd per soort (`urenapp/routes.mjs:347-367`). Het scherm stelt de soort, de km per soort en de reistijd voor (`urenapp/logica.js:232-273`); twee of drie cijfers als reistijd zijn minuten (`urenapp/logica.js:278-281`); staat er die dag al een los reisuur, dan stelt het 0 voor (`urenapp/urenapp.js:953-955`); staat er al een reis naar dezelfde plek, dan staat Geen reis voor (`urenapp/urenapp.js:984-985`); gaat een bestaand reisuur bij Opslaan weg, dan staat dat er vooraf bij (`urenapp/urenapp.js:968-973`).
- **Gegevens:** schrijft `rit.reis`, `uur` (met `reis_van`); leest `rit`, `uur`, `taak`, `project_taak`.
- **Toets:** `urenapp/toets.mjs:398-583`.
- **Zekerheid:** `[gecontroleerd]`; de stand van de vlaggen in productie is `[onbekend]`.

### URN-35 De reisvraag achteraf op de dag

- **Wat:** bij een klantuur zonder reis staat één regel Reis naar …? met knoppen; één tik schrijft heen en terug met de voorgestelde reistijd of legt vast dat er geen reis of geen reisuur was.
- **Wie:** `uur.eigen` en `rit.eigen`, niet het agent-account, reisrij aan (`urenapp/routes.mjs:372`, `urenapp/routes.mjs:376`).
- **Waar:** Uren-app, bij Te bevestigen en in het venster van de dag (`reisVraagRij`, `urenapp/urenapp.js:469-490`).
- **Routes:** `POST /api/urenreis` (`urenapp/routes.mjs:371-410`).
- **Regels:** alleen `retour` of `geen` (`urenapp/routes.mjs:374-375`). Het uur is van de gebruiker, geen correctie, niet vergrendeld, geen reisuur en de week is open (`urenapp/routes.mjs:377-380`); er hangt nog geen reisuur aan (`urenapp/routes.mjs:381`). De plek is die van de rit of komt uit het verzoek en is geen kantoor of thuis (`urenapp/routes.mjs:383-384`). Met een reistijd geeft de server 409 als er die dag al een reis naar die plek staat of al een los reisuur (`urenapp/routes.mjs:389-393`). Geen bij een rit met km wordt de soort `retour` zonder reisuur (`urenapp/routes.mjs:396`). Heeft het uur nog geen rit, dan komt die erbij; de km alleen als er die dag nog geen km naar die plek staan (`urenapp/routes.mjs:400-407`). Welke uren de vraag krijgen bepaalt `UrenLogica.reisOpen` (`urenapp/logica.js:291-304`).
- **Gegevens:** schrijft `rit`, `uur`.
- **Toets:** `urenapp/toets.mjs:398-583`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-36 Het adres van een plek vastleggen

- **Wat:** bij een bestemming zonder route vult de medewerker één keer het adres in; daarna rekent de routeberekening ermee. De plek is van het team.
- **Wie:** `rit.eigen`, niet het agent-account, reisrij aan (`urenapp/routes.mjs:414-415`).
- **Waar:** Uren-app, in het stukvenster als de route een 404 geeft (`urenapp/urenapp.js:897-902`, `urenapp/urenapp.js:1047`).
- **Routes:** `POST /api/urenplek` (`urenapp/routes.mjs:413-427`).
- **Regels:** naam 2 tot 200 tekens, adres 4 tot 200 tekens (`urenapp/routes.mjs:417-418`). Een bestaand adres verandert alleen wie het zette of de eigenaar, anders 409 (`urenapp/routes.mjs:421-424`). Het antwoord bevat alleen het id; de audit `plek.adres` bevat geen adres (`urenapp/routes.mjs:425-426`).
- **Gegevens:** schrijft `plek`.
- **Toets:** `urenapp/toets.mjs:398-583` (het adres van een plek, zie `urenapp/toets.mjs:18`).
- **Zekerheid:** `[gecontroleerd]`.

### URN-37 Rapport in de Uren-app

- **Wat:** per persoon en periode de uren per dag en project, het aantal kantoor-, klant- en thuisdagen, de ritten en km, de km per klant en signalen; als bestand een CSV. Wie mag goedkeuren ziet hier ook de weken die wachten (URN-09).
- **Wie:** iedereen zichzelf; met `uur.alle.lezen` iedereen of één persoon (`urenapp/routes.mjs:222-224`).
- **Waar:** Uren-app, scherm Rapport (`toonRapport`, `urenapp/urenapp.js:1185-1250`); afdrukken via de browser (`urenapp/urenapp.js:1236`).
- **Routes:** `GET /api/urenrapport?van=&tot=&gebruiker=` en met `csv` (`urenapp/routes.mjs:201-281`).
- **Regels:** de periode is hooguit 370 dagen (`urenapp/routes.mjs:203`). De km-vergoeding komt alleen mee met `rit.overzicht` en alleen met een vastgelegd tarief (`urenapp/routes.mjs:228-231`, `urenapp/routes.mjs:249`). Signalen: een rit naar een klant zonder uren bij die klant op die dag (`urenapp/routes.mjs:251-253`), een afgelopen week onder de norm vanaf de eerste uren in de periode (`urenapp/routes.mjs:259-264`), een dag met uren zonder omschrijving (`urenapp/routes.mjs:265`). De lijst feedback komt alleen mee voor de eigenaar, hooguit 50 meldingen (`urenapp/routes.mjs:271-273`). De CSV heeft per persoon regels `uur`, `rit` en `totaal` (`urenapp/routes.mjs:276-280`).
- **Gegevens:** leest `uur`, `rit`, `gebruiker`, `project`, `klant`, `taak`, `rit_tarief`, `feedback`.
- **Toets:** `urenapp/toets.mjs:118`, `urenapp/toets.mjs:173`, `urenapp/toets.mjs:181`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-38 Uren per project exporteren

- **Wat:** de uren op één project over een periode als CSV, zonder tarief, bedrag of factureerbaar.
- **Wie:** met `uur.alle.lezen` iedereen op het project; de projectleider van dat project met `werk.gebruiken` ook; ieder ander alleen de eigen regels (`urenapp/routes.mjs:212`, `urenapp/routes.mjs:215`).
- **Waar:** Uren-app, Rapport, keuze Uren per project exporteren (`urenapp/urenapp.js:1239-1243`).
- **Routes:** `GET /api/urenrapport?van=&tot=&project=` (`urenapp/routes.mjs:204-221`).
- **Regels:** een onbekend project geeft 404 (`urenapp/routes.mjs:210-211`). Kolommen: Datum, Medewerker, Project, Klant, Taak, Uren als decimaal, Uren als `u:mm`, Notitie (`urenapp/routes.mjs:217-218`). De notitie van een ander die op de privéregel `PRIVE` past blijft leeg (`urenapp/routes.mjs:219`).
- **Gegevens:** leest `uur`, `gebruiker`, `project`, `klant`, `taak`.
- **Toets:** `urenapp/toets.mjs:136`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-39 Herinnering bij een lege dag

- **Wat:** op een werkdag krijgt wie dat zelf aanzette één pushmelding met een vaste tekst als zijn dag nog geen uren heeft.
- **Wie:** actieve gebruikers met een toestel waarop `uren` aan staat (`urenapp/herinnering.mjs:40-43`).
- **Waar:** geen scherm; de melding opent de Uren-app (`urenapp/sw.js:67-89`).
- **Routes:** geen route; de taak `uren-herinnering` (`server.mjs:2114-2119`); functie `urenHerinnerRonde` (`urenapp/herinnering.mjs:34-72`).
- **Regels:** stand `aan` als `uren.herinnering` aan staat, `schaduw` als alleen `uren.herinnering.schaduw` aan staat, anders `uit` (`urenapp/herinnering.mjs:20`, `urenapp/herinnering.mjs:36`). Alleen op maandag tot en met vrijdag, geen feestdag, tussen 17:00 en 20:00 Nederlandse tijd (`urenapp/herinnering.mjs:17`, `urenapp/herinnering.mjs:23`, `urenapp/herinnering.mjs:39`). Niet als de dag uren heeft of een goedgekeurde hele vakantiedag is (`urenapp/herinnering.mjs:25-26`). Niet als de eigen agenda van die dag een afwezigheid toont; een fout bij het lezen telt als niet afwezig (`urenapp/herinnering.mjs:47`, `urenapp/herinnering.mjs:75`, `server.mjs:2115`). Hooguit één per persoon per dag: de rij in `uren_herinnering_dag` komt er voor het versturen (`urenapp/herinnering.mjs:48-49`). In de schaduw wordt alleen vastgelegd (`urenapp/herinnering.mjs:50`). Vlak voor versturen wordt opnieuw gekeken of de dag leeg is en de stand `aan`; zo niet, dan gaat de rij weg (`urenapp/herinnering.mjs:55-58`). De tekst is `DZT Uren` met `Je uren van vandaag staan nog leeg.` (`urenapp/herinnering.mjs:17`, `urenapp/herinnering.mjs:61`). Een verlopen toestel wordt gemarkeerd (`urenapp/herinnering.mjs:63`).
- **Gegevens:** schrijft `uren_herinnering_dag`, `push_toestel`; leest `uur`, `verlof`, `push_toestel`, `app_users`, `gebruiker`, `feature_flag`.
- **Toets:** `urenapp/toets.mjs:369`.
- **Zekerheid:** `[gecontroleerd]`; `stuurPush` en `feestdag` zijn niet gelezen.

### URN-40 Meldingen per toestel aan- en uitzetten

- **Wat:** per toestel de herinnering van Uren, de seizoensmelding en de ticketmelding aan- of uitzetten.
- **Wie:** `uur.eigen`, niet het agent-account; de soort `werk` alleen met `werk.gebruiken` of `werk.eigen` (`urenapp/routes.mjs:431`, `urenapp/routes.mjs:437`, `urenapp/routes.mjs:441`).
- **Waar:** Uren-app, Instellingen (`herinnerKaart`, `urenapp/urenapp.js:1473-1510`).
- **Routes:** `GET /api/urenpush` (`urenapp/routes.mjs:430-435`), `POST /api/urenpush` (`urenapp/routes.mjs:436-458`).
- **Regels:** uitzetten zet alleen de kolom van die soort op dat toestel uit (`urenapp/routes.mjs:443-446`). Aanzetten vraagt de publieke pushsleutel op de server (503 zonder, `urenapp/routes.mjs:448`), keurt de inschrijving (`urenapp/routes.mjs:449-450`), maakt zo nodig een rij in `app_users` (`urenapp/routes.mjs:451-452`) en schrijft het toestel; een toestel dat op een ander account staat geeft 409 (`urenapp/routes.mjs:453-456`). De servicewerker meldt een gewisselde inschrijving opnieuw aan met de soorten die aan stonden (`urenapp/sw.js:92-105`). De werker krijgt een eigen scope `/urenapp` buiten de host `uren.` (`urenapp/urenapp.js:1482`).
- **Gegevens:** schrijft `push_toestel`, `app_users`.
- **Toets:** `urenapp/toets.mjs:369`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-41 Offline in de Uren-app: kopie en wachtrij (achter een vlag)

- **Wat:** zonder verbinding tekent Mijn week met de laatst bewaarde antwoorden; een geschreven of aangepast stuk en een Nee op een voorstel wachten op het toestel en gaan weg zodra er verbinding is. De schil opent ook zonder verbinding.
- **Wie:** met `uren.offline` aan en `uren.offline.team` uit alleen de eigenaar (`urenapp/routes.mjs:52`).
- **Waar:** Uren-app: de kaart bovenaan Mijn week (`offlineKaart`, `urenapp/urenapp.js:189-206`) en regels in het venster van de dag (`urenapp/urenapp.js:507-508`).
- **Routes:** `GET /api/urenoffline` (`urenapp/routes.mjs:341`); de wachtrij speelt `POST /api/urenstuk` en `POST /api/urenvoorstel` af met de koppen `idempotency-key` en `x-dzt-als` (`urenapp/offline.js:163`).
- **Regels:** zie sectie 10.
- **Gegevens:** `localStorage` op het toestel onder `uren.off.`; de caches `dzt-uren-1` en `dzt-uren-aan`; op de server alleen `command_receipt`.
- **Toets:** `urenapp/toets.mjs:629-845`, `urenapp/toets.mjs:267`, `urenapp/toets.mjs:51`.
- **Zekerheid:** `[gecontroleerd]`; `dztOffline` (`dzt-schil.js`) is niet gelezen.

### URN-42 Offline in Command: uren in de wachtrij

- **Wat:** het scherm Uren in Command werkt met een lokale kopie; een nieuw, gewijzigd of gewist uur wacht in een wachtrij en staat in de lijst als wachtend.
- **Wie:** de ingelogde gebruiker van Command.
- **Waar:** Command (`app.js:5096-5300`).
- **Routes:** `POST /api/uren`, `PUT /api/uren/:id` en `DELETE /api/uren/:id` mogen wachten (`app.js:5096`); al het andere van Uren geeft zonder verbinding een melding (`app.js:5170`).
- **Regels:** een nieuw wachtend uur krijgt een negatief id en `wachtend: true` (`app.js:5186`, `app.js:5225-5229`); meerdere wijzigingen op één uur worden samengevoegd op de versie waarop begonnen is (`app.js:5175-5178`); wijzigen en daarna wissen wordt alleen wissen (`app.js:5180-5182`); een wachtende regel is niet aan te klikken (`app.js:692`). De app haalt vooraf de uren en weken van deze week en de drie weken ervoor op (`app.js:5277-5282`). Een kopie telt 14 dagen (`app.js:5147-5148`).
- **Gegevens:** IndexedDB op het toestel (naam niet in de gelezen regels).
- **Toets:** geen toets gevonden in de gelezen delen `[onbekend]`.
- **Zekerheid:** `[gecontroleerd]` voor de gelezen regels; het versturen van de wachtrij van Command is niet gelezen.

### URN-43 Instellingen in de Uren-app

- **Wat:** één scherm met de drie meldingen per toestel (URN-40) en het eigen vertrekadres.
- **Wie:** `uur.eigen` (het scherm is anders verborgen, `urenapp/urenapp.js:1715`); het vertrekadres met `rit.eigen` (`urenapp/urenapp.js:652`).
- **Waar:** Uren-app, scherm Instellingen (`toonInstellingen`, `urenapp/urenapp.js:651-662`; `vertrekVenster`, `urenapp/urenapp.js:682-692`).
- **Routes:** `GET /api/urenpush`; `GET` en `PUT /api/mijnvertrekadres` (module Ritten).
- **Regels:** op Mijn week staat één keer de vraag om het vertrekpunt te zetten, met Later onthouden op het toestel (`urenapp/urenapp.js:638-641`).
- **Gegevens:** via de genoemde routes.
- **Toets:** `urenapp/toets.mjs:846`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-44 Hulp, feedback en links naar andere schillen

- **Wat:** een uitlegvenster (de vraagtekenknop), een knop Feedback geven en links Naar Command en Naar Learning.
- **Wie:** iedere gebruiker van de Uren-app; Naar Command op een eigen host alleen als `ik.command` gezet is (`urenapp/urenapp.js:21-25`); Naar Learning alleen op de host `uren.` voor wie Learning heeft (`urenapp/urenapp.js:28-31`).
- **Waar:** Uren-app (`hulpVenster` op `urenapp/urenapp.js:676-679`, `feedbackKnop` op `urenapp/urenapp.js:1607-1617`).
- **Routes:** `POST /api/feedback` (module Kantoor, `urenapp/urenapp.js:1613`).
- **Regels:** op het portaal staat de feedbackknop niet in de app zelf (`urenapp/urenapp.js:1608`). De uitleg verwijst naar de handleiding in Learning (`urenapp/urenapp.js:666`, `urenapp/urenapp.js:674`).
- **Gegevens:** geen eigen tabellen.
- **Toets:** `urenapp/toets.mjs:396`.
- **Zekerheid:** `[gecontroleerd]`.

### URN-45 Het scherm Uren in Command

- **Wat:** de week van een medewerker als lijst of als raster, met de weekstatus, de knoppen van de weekroute, de timer, de agendasuggesties en per dag ook ritten en bonnen. Het urenvenster schrijft één regel of per aangevinkte dag één regel over meerdere dagen.
- **Wie:** menu-item met `uur.eigen`, `rit.eigen` of `decl.eigen` (`app.js:240`); een andere medewerker kiezen met `uur.alle.lezen` (`app.js:720-721`).
- **Waar:** Command `#uren` (`toonUren`, `app.js:656-835`; `uurVenster`, `app.js:912-1098`). Op `app.dztechnologies.dev` stuurt de app door naar `/urenapp` op het portaal als er verbinding is en er niets in de wachtrij staat; de eigenaar altijd, een ander alleen zonder eigen Google-sessie (`app.js:117-122`, `app.js:129-143`).
- **Routes:** `GET /api/uren`, `GET /api/weken`, `GET /api/timer`, `GET /api/agendakoppeling`, `GET /api/agenda` (`app.js:665-670`); `POST /api/uren`, `PUT /api/uren/:id`, `DELETE /api/uren/:id` (`app.js:1069-1070`, `app.js:1092`); `GET /api/urenvoorstel?reizen=1` (`app.js:1021`); `GET /api/urenkopie` (`app.js:1038`).
- **Regels:** het venster kent Soort Werk of Reis; Reis zet de taak op `travel hours` van het project en meldt het als die taak ontbreekt (`app.js:924-933`, `app.js:1062`). Tijd als duur of als van–tot; de tijden komen in de notitie (`app.js:949-955`, `app.js:1063`). Met T/m komt er per dag een regel, hooguit 31 dagen, weekend uit tot aangevinkt (`app.js:985-1007`, `urenapp/logica.js:309-319`); elke dag is een eigen `POST /api/uren` met een eigen sleutel en een geweigerde dag wordt gemeld terwijl de rest staat (`app.js:1067-1082`). De kwalificatie is te kiezen (`app.js:896-897`). Een regel met bron `assistent` of `agenda-automatisch` heeft de knop Ongedaan (`app.js:913`, `app.js:1093`). Een vergrendelde regel opent voor een beoordelaar het correctievenster (`app.js:691-693`). In het raster is de schaal 0,55 pixel per minuut (`app.js:769`).
- **Gegevens:** via de genoemde routes.
- **Toets:** geen toets van het scherm gevonden; de routes zitten in `toets.mjs:453`.
- **Zekerheid:** `[gecontroleerd]` voor de gelezen regels van `app.js`.

### URN-46 De schakelaars van Uren zetten op de server

- **Wat:** een script leest en zet de vlaggen van Uren: de assistent, de herinnering, de reisrij en offline.
- **Wie:** wie op de server het script draait met de eigenaarsrol van de database (`scripts/uren.mjs:17`).
- **Waar:** geen scherm; `npm run uren -- …` (`scripts/uren.mjs:1-13`). Command toont de standen alleen-lezen aan de eigenaar (`GET /api/schakelaars`, `server.mjs:680-683`).
- **Routes:** geen.
- **Regels:** `herinnering stand|aan|schaduw|uit` zet `uren.herinnering` en `uren.herinnering.schaduw` (`scripts/uren.mjs:21-26`); `reis stand|aan|team|uit` zet `uren.reisrij` en `uren.reisrij.team` (`scripts/uren.mjs:33-38`); `offline stand|aan|team|uit` zet `uren.offline` en `uren.offline.team` (`scripts/uren.mjs:64-70`); `stand|aan|uit` zet `uren.automatisch` (`scripts/uren.mjs:74-75`). Een sleutel die niet bestaat geeft een waarschuwing (`scripts/uren.mjs:19`).
- **Gegevens:** schrijft `feature_flag`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor regels 1-75; de laatste regels van het script zijn niet gelezen.

## 5. Gegevens

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `uur` | Eén urenregel: medewerker, project, taak, datum, `duur_min`, notitie, `factureerbaar`, `kwalificatie`, `vergrendeld`, `factuur`, `row_version`, `correctie_van`, `timer_sec`, `kosttarief_cent`, `verkooptarief_cent`, `bron`, `reis_van`, Harvest-velden | `001-basis.sql:57`; kolommen in `002-geld-en-minuten.sql:5-9`, `004-audit-en-idempotentie.sql:29`, `009-uren-week.sql:25-38`, `009-uren-week.sql:66`, `029-uren-assistent.sql:5`, `1111-uren-mcp.sql:4-5`, `1153-uur-bron-agenda.sql:5-6`, `1185-reisrij.sql:11` | geschreven door `server.mjs`, `uren.mjs`, `urenimport.mjs`, `urenapp/routes.mjs`; gelezen door die en door `urenapp/herinnering.mjs` |
| `uur_week` | Weekstatus per medewerker: status, ingediende regel-id's, totaal, wie indiende en beoordeelde, reden of opmerking | `009-uren-week.sql:7` | `uren.mjs`, `server.mjs` |
| `timer` | De lopende timer per medewerker, met `plek` en `werkitem_id` | `009-uren-week.sql:39`; `998-uren-herinnering.sql:18`; `1020-werk.sql` (kolom `werkitem_id`) | `uren.mjs`, `urenapp/routes.mjs` |
| `tarief` | Kost- en verkooptarieven in centen per uur met ingangsdatum | `009-uren-week.sql:50` | `uren.mjs` |
| `agenda_auto_run` | Welke dagen de agenda-automaat per medewerker deed, met tellingen | `010-agenda-per-persoon.sql:6` | `uren.mjs` |
| `uur_assistent` | Per medewerker en voorstel het antwoord `auto` of `nee` en het uur dat eruit kwam | `029-uren-assistent.sql:7` | `uren.mjs`, `urenapp/routes.mjs` |
| `projectstap_uur` | Koppeling uur aan projecttaak | `1520-uren-per-taak.sql:6` | `uren.mjs`, `server.mjs`, `urenapp/routes.mjs` |
| `werk_uur` | Koppeling uur aan ticket of werkitem | `1020-werk.sql:91` | `uren.mjs`, `urenapp/routes.mjs` |
| `uren_herinnering_dag` | Per medewerker en dag de stand van de herinnering | `998-uren-herinnering.sql:8` | `urenapp/herinnering.mjs` |
| `plek` | Naam en adres van een plek voor de routeberekening | `1185-reisrij.sql:16` | `urenapp/routes.mjs` (schrijven) |
| `app_feedback` | Feedback per module uit de eerste versie van de Uren-app | `996-urenapp.sql:8` | niet gelezen of geschreven door de gelezen code; `urenapp/routes.mjs:271-273` leest `feedback` |
| `rit` | Ritten; de Uren-app schrijft de rit bij een uur en de kolommen `reis` en `doel` | `016-ritten.sql:4`; `1185-reisrij.sql:7`; `1187-rit-doel.sql:5` | `urenapp/routes.mjs`, `server.mjs:728` (module Ritten is eigenaar) |
| `push_toestel`, `app_users` | Toestellen voor push, met de kolom `uren` | `117-push-vraag.sql:3`, `101-mail-basis.sql:1`; `998-uren-herinnering.sql:6` | `urenapp/routes.mjs`, `urenapp/herinnering.mjs` |
| `feature_flag` | De vlaggen van sectie 8 | `006-koppelingen-en-flags.sql:3` | via `vlag` (`hulp.mjs:33`) |
| `audit_event`, `command_receipt` | Audit en de bon per Idempotency-Key | `004-audit-en-idempotentie.sql:3`, `004-audit-en-idempotentie.sql:21` | via `audit` en `muteer` (`server.mjs:1134-1169`) |
| `gebruiker`, `rol_permissie`, `gebruiker_uit` | Accounts met `uren_week` en `agenda_auto`, rechten per rol, modules uit per persoon | `001-basis.sql:5`, `003-identiteit-en-rechten.sql:7`, `018-toegang-per-persoon.sql:4` | gelezen door `uren.mjs`, `urenimport.mjs`, `urenapp/routes.mjs` |
| `klant`, `project`, `taak`, `project_taak` | Stamdata | `001-basis.sql:16`, `001-basis.sql:35`, `001-basis.sql:26`, `001-basis.sql:47` | alleen gelezen |
| `projectstap`, `werkitem`, `werk_alias` | Projecttaken en tickets | `1046-projectsoort.sql:10`, `1020-werk.sql:32`, `1020-werk.sql:85` | alleen gelezen |
| `factuur_regel` | Of een uur op een factuur staat | `011-facturen.sql:52` | gelezen in `uren.mjs:865` |
| `notitie` | Voorbereidingsnotitie bij een afspraak | `020-notities.sql:5` | gelezen in `uren.mjs:943` |
| `verlof` | Goedgekeurde vakantiedag | `1550-verlof.sql:18` | gelezen in `urenapp/herinnering.mjs:26` |
| `mail_messages`, `mailboxes`, `mailbox_grants`, `mail_weging` | Uitgaande mail voor werk zonder tijd | `101-mail-basis.sql:31`, `101-mail-basis.sql:5`, `101-mail-basis.sql:11`, `113-mail-weging.sql:3` | gelezen in `uren.mjs:652-656` |
| `feedback` | Meldingen van het team | `1062-feedback.sql:6` | gelezen in `urenapp/routes.mjs:271-273` |
| `rit_tarief` | Tarief per km | `016-ritten.sql:30` | gelezen via `TARIEF_OP` (`ritten.mjs:144`) in `urenapp/routes.mjs:231` |

Functies in de database die de module aanroept: `learning.op_stage` en `learning.urenkeurder` (`uren.mjs:775`; `migraties/992-stage-keurder.sql:3`, `migraties/991-stagiair-uren.sql:16`), `learning.dagplan_af` (`uren.mjs:629`; `migraties/995-dagplan.sql:36`), `uur_slot` (`migraties/001-basis.sql:78`), `uur_week_inbox` (`migraties/1105-inbox-breed.sql:17`, `migraties/1201-uren-opmerking.sql:5`).

Eenheden en vaste afspraken:

- Tijd in hele minuten (`duur_min`), 1 tot 1440 per regel; een correctieregel mag negatief zijn, van -1440 tot 1440 en niet 0 (`migraties/009-uren-week.sql:34-35`).
- Geld in hele centen; tarieven gaan als tekst over JSON (`uren.mjs:916`, `uren.mjs:924`, `server.mjs:573`).
- Km in hectometers (`km_hm`) (`urenapp/routes.mjs:320`, `urenapp/urenapp.js:84`, `urenapp/urenapp.js:87`).
- Een week is de maandag als datum (`uren.mjs:20-24`, `migraties/009-uren-week.sql:9`).
- De dag is de kalenderdag in `Europe/Amsterdam` (`uren.mjs:27`, `urenapp/herinnering.mjs:21`, `urenapp/urenapp.js:89`).
- `kwalificatie` is `factureerbaar`, `inbegrepen` of `intern`; `factureerbaar` volgt de kwalificatie (`migraties/009-uren-week.sql:28`).
- `bron` is leeg, `assistent`, `claude` of `agenda-automatisch` (`migraties/1153-uur-bron-agenda.sql:6`).
- De herkomst van een voorstel staat achter in de notitie als `— uit agenda`, `— uit mail`, `— uit Linear` of `— uit dagplan` (`uren.mjs:545`, `uren.mjs:605`, `uren.mjs:642`, `uren.mjs:676-678`).
- Een van–tot staat vooraan in de notitie als `uu:mm–uu:mm` (`urenapp/logica.js:193-203`).
- De rit van een uur heeft `agenda_id = 'uur:<id>'` (`urenapp/routes.mjs:35`).

## 6. Regels en harde grenzen

- **Weekslot.** In een ingediende of goedgekeurde week kan geen regel erbij, eruit of worden gewijzigd (`uren.mjs:39-44`, aangeroepen in `uren.mjs:61` en `uren.mjs:106`). Indienen, beoordelen en schrijven in dezelfde week wachten op elkaar via een advisory lock op medewerker en week (`uren.mjs:33-38`).
- **Vergrendeld is vast.** De server weigert een vergrendelde regel (`uren.mjs:105`); de database weigert het ook met de trigger `uur_slot`, behalve als `app.import` op `aan` staat (`migraties/001-basis.sql:78-86`).
- **Goedgekeurd gaat niet meer open.** Terugsturen kan alleen vanuit `ingediend` (`uren.mjs:846`); na goedkeuren kan alleen een correctieregel (`uren.mjs:855-878`).
- **Nooit de eigen week.** Goedkeuren en corrigeren van eigen uren kan alleen de eigenaar (`uren.mjs:771`, `uren.mjs:828`, `uren.mjs:860`).
- **Hooguit 24 uur per dag** per medewerker over alle regels samen (`uren.mjs:63-64`).
- **Gelijktijdig wijzigen.** `PUT` en `DELETE` op een uur vragen `row_version`; een verschil geeft 409 (`server.mjs:709-711`, `server.mjs:722-725`).
- **Idempotentie.** Elke `POST` vraagt een `Idempotency-Key` in de vorm van een UUID (`server.mjs:1139-1141`); dezelfde sleutel met hetzelfde verzoek geeft het eerste antwoord, met een ander verzoek 409 (`server.mjs:1155-1162`). `POST /api/urenvoorbeeld` is uitgezonderd (`server.mjs:1116`).
- **Eén transactie per mutatie.** De route en de audit lopen in één transactie; een fout draait alles terug (`server.mjs:1149-1169`). Hooguit drie mutaties tegelijk, wachten hooguit 60.000 ms (`server.mjs:1127-1131`).
- **Account van de wachtrij.** Een verzoek met de kop `x-dzt-als` wordt geweigerd als een ander account is aangemeld (`server.mjs:1144-1145`).
- **CSRF.** Een `POST` of `PUT` moet JSON zijn en mag geen vreemde herkomst hebben (`server.mjs:1173-1177`).
- **Niet van jou is niet gevonden.** Een uur van een ander geeft 404 in plaats van 403 (`uren.mjs:13`, `uren.mjs:104`).
- **Audit.** Acties die de gelezen code schrijft: `uur.aangemaakt`, `uur.gewijzigd`, `uur.gewist`, `uur.gecorrigeerd`, `week.ingediend`, `week.goedgekeurd`, `week.teruggestuurd`, `week.ingetrokken`, `timer.gestart`, `timer.weggegooid`, `tarief.toegevoegd`, `uurvoorstel.nee`, `agenda.auto_aan`, `agenda.auto_uit`, `<soort>.gekoppeld`, `<soort>.ontkoppeld`, `uren.geimporteerd`, `plek.adres` (vindplaatsen bij de functionaliteiten). Zonder eigen audit-aanroep in de gelezen code: `POST /api/urenpush` (`urenapp/routes.mjs:436-458`), het zetten van `timer.plek` (`urenapp/routes.mjs:314`), het zetten van `rit.reis`, `rit.doel` en `uur.reis_van` (`urenapp/routes.mjs:63`, `urenapp/routes.mjs:69`, `urenapp/routes.mjs:87`), het antwoord `auto` in `uur_assistent` (`uren.mjs:715`, `uren.mjs:975`).
- **Tarieven alleen toevoegen** (`migraties/009-uren-week.sql:63`, `migraties/009-uren-week.sql:76`); een goedgekeurde regel houdt het tarief van het moment van goedkeuren (`uren.mjs:783`).
- **Automaten schrijven alleen wat zeker is**; twijfel blijft een voorstel of vraag (`uren.mjs:541`, `uren.mjs:709`).
- **Privacy.** De herinnering heeft een vaste tekst zonder inhoud (`urenapp/herinnering.mjs:17`). Zeg het geeft het model alleen de zin, de datum en projectnamen met klantnaam (`urenapp/zeg.mjs:13-21`). De kopie op het toestel bevat geen tarieven, bedragen, adressen of accounts van anderen (`urenapp/offline.js:35-42`). Privétitels uit de agenda worden nooit een voorstel (`uren.mjs:135`, `uren.mjs:146`). Het adres van een plek gaat niet terug naar het scherm (`urenapp/routes.mjs:426`).
- **Alleen de eigen agenda.** Een agenda telt alleen als het adres dat van de gebruiker is (`uren.mjs:415`).

## 7. Achtergrondtaken

De kolom Soort komt uit `inventaris/04-achtergrondtaken.md`.

| Taak | Soort | Interval (code) | Wat hij doet | Vindplaats |
|---|---|---|---|---|
| `agenda-automaat` | regel | `600_000` | Vanaf 06:00 Nederlandse tijd: voor wie `agenda_auto` aan heeft de zekere afspraken van de laatste drie dagen als uren schrijven, per dag één keer (URN-21). Staat binnen het blok dat niet draait als `UREN_PG` gezet is | `server.mjs:2386-2391`, `server.mjs:2262`, `uren.mjs:734-764` |
| `uren-automaat` | regel | `3600_000` | Vanaf 06:00 Nederlandse tijd: de zekere voorstellen van de eigenaar van deze week tot en met gisteren schrijven, of in de schaduw alleen tellen (URN-25). Zelfde blok | `server.mjs:2393-2398`, `server.mjs:2262`, `uren.mjs:691-727` |
| `uren-herinnering` | regel | `5 * 60e3` | Op een werkdag tussen 17:00 en 20:00 een push naar wie zijn dag nog leeg heeft (URN-39) | `server.mjs:2114-2119`, `urenapp/herinnering.mjs:34-72` |

Alle drie lopen via het register `elke` (`server.mjs:1740-1743`): nooit twee rondes van dezelfde taak tegelijk (`achtergrond.mjs:147`).

## 8. Flags en instellingen

| Sleutel | Wat hij aan of uit zet | Beginwaarde | Vindplaats |
|---|---|---|---|
| `uren.automatisch` | Aan: de assistent schrijft zekere uren voor de eigenaar en de agenda-automaat slaat hem over. Uit: schaduw | false | `migraties/029-uren-assistent.sql:20-21`; `uren.mjs:693`, `uren.mjs:736` |
| `uren.reisvraag` | Aan: de reisherkenning uit de agenda draait en geeft een reisvraag | false | `migraties/1155-uren-reisvraag.sql:5-6`; `uren.mjs:413` |
| `uren.reisrij` | Aan: de reisrij in de Uren-app, voor de eigenaar | false | `migraties/1185-reisrij.sql:27`; `urenapp/routes.mjs:50` |
| `uren.reisrij.team` | Aan, samen met `uren.reisrij`: de reisrij voor iedereen | false | `migraties/1185-reisrij.sql:28`; `urenapp/routes.mjs:50` |
| `uren.offline` | Aan: kopie en wachtrij op het toestel, voor de eigenaar | false | `migraties/1188-uren-offline.sql:6`; `urenapp/routes.mjs:52` |
| `uren.offline.team` | Aan, samen met `uren.offline`: offline voor iedereen | false | `migraties/1188-uren-offline.sql:7`; `urenapp/routes.mjs:52` |
| `uren.herinnering` | Aan: de herinnering wordt verstuurd | false | `migraties/998-uren-herinnering.sql:21`; `urenapp/herinnering.mjs:16`, `urenapp/herinnering.mjs:20` |
| `uren.herinnering.schaduw` | Aan, met `uren.herinnering` uit: alleen vastleggen wie een herinnering zou krijgen | true | `migraties/998-uren-herinnering.sql:22`; `urenapp/herinnering.mjs:20` |

De stand van deze vlaggen in productie is `[onbekend]`: het is inhoud van de database.

Instellingen per persoon of per toestel:

- `gebruiker.agenda_auto`: de agenda-automaat voor die medewerker (`migraties/010-agenda-per-persoon.sql:4`).
- `gebruiker.uren_week`: de normuren, in Beheer te zetten als tekst van 0 tot 80 met hooguit één decimaal (`migraties/001-basis.sql:11`, `server.mjs:767-768`).
- `learning.profiel.keurder`: `begeleider` of `eigenaar` voor de week van een stagiair (`migraties/991-stagiair-uren.sql:12`).
- `push_toestel.uren`: de herinnering op dat toestel (`migraties/998-uren-herinnering.sql:6`).
- Op het toestel (`localStorage`): `uren.off.*` (offline), `uren.waar` (de laatste keuze bij Waar, `urenapp/urenapp.js:771`, `urenapp/urenapp.js:1136`), `uren.vertrek.later` (`urenapp/urenapp.js:638-641`), `uren.moment.<week>` (`urenapp/urenapp.js:602-603`).
- Omgeving: `UREN_PG` zet de twee automaten en het model van Zeg het uit (`server.mjs:2262`, `server.mjs:949`). `PROEF_REIS` en `PROEF_OFFLINE` zetten in de proef de vlaggen aan (`scripts/proef.mjs:132-138`).

Vaste grenzen in de code: import hooguit 2000 regels en 3.000.000 bytes (`urenimport.mjs:19-20`); werk zonder tijd 30 minuten (`uren.mjs:574`); leren uit 180 dagen (`uren.mjs:238`); de agenda-automaat drie dagen terug (`uren.mjs:734`); de reisvraag 14 dagen ruimer lezen en zeven dagen tonen (`uren.mjs:434`); Zeg het 30 keer per dag (`urenapp/routes.mjs:291`); de herinnering van 17:00 tot 20:00 (`urenapp/herinnering.mjs:17`); de kopie op het toestel 14 dagen (`urenapp/offline.js:89`).

## 9. Koppelingen

**Andere modules**

- Ritten en reiskosten (`ritten.mjs`, `reiskosten.mjs`, `ritnalopen.mjs`, `vertrekadres.mjs`): de Uren-app schrijft de rit bij een uur via `POST /api/ritten` en leest `GET /api/ritten`, `GET /api/ritafstand` en `GET /api/mijnvertrekadres` (`urenapp/routes.mjs:85`, `urenapp/urenapp.js:288`, `urenapp/urenapp.js:1039`); Ritten gebruikt `weekOpen` en `amsterdamDatum` uit `uren.mjs` (`ritten.mjs:15`); Ritten nalopen gebruikt `agendaSuggesties` en `fysiekePlek` (`ritnalopen.mjs:11`); de import gebruikt `csvRijen` uit `ritten.mjs` (`urenimport.mjs:16`). De Uren-app toont de schermen Ritten en bonnen en Ritten nalopen uit `ritten/schermen.js` (`urenapp/urenapp.js:1625-1628`).
- Declaraties: de Uren-app toont en schrijft bonnen via `/api/declaraties` (`urenapp/urenapp.js:211-276`, `urenapp/urenapp.js:302`); Declaraties gebruikt `weekOpen` (`declaraties.mjs:9`).
- Verlof (`verlof/`): de Uren-app toont het scherm Verlof en gebruikt verlof in het weekbeeld (`urenapp/urenapp.js:296-299`, `urenapp/urenapp.js:1512-1604`); de herinnering leest `verlof` (`urenapp/herinnering.mjs:26`).
- Payroll: leest `uur` en `uur_week` (`inventaris/03-tabellen.md`, regels 672 en 674); niet gelezen.
- Facturen (`facturen.mjs`): een uur met `uur.factuur` of op een `factuur_regel` is niet te corrigeren (`uren.mjs:863-865`); hoe Facturen de goedgekeurde uren en het tarief op de regel gebruikt is niet gelezen `[onbekend]`.
- Team-MCP (`urenmcp/`): schrijft uren via de routes van deze module en gebruikt `PRIVE`, `maandagVan` en `amsterdamDatum` (`urenmcp/mcp.mjs:47`, `server.mjs:1276`); een uur via die weg heeft bron `claude` (`migraties/1111-uren-mcp.sql:2-5`).
- Harvest-import (`harvest.mjs`): schrijft `uur` met de uitzondering `app.import` (`migraties/001-basis.sql:77-81`); niet gelezen.
- Stamdata: `GET /api/lijsten` levert klanten, projecten, taken, de koppeling project-taak en de laatst gebruikte combinaties van de gebruiker zonder gekoppelde reisuren (`server.mjs:527-555`, `server.mjs:540-541`).
- Werk (`werk/routes.mjs`): boekt uren op een ticket via `uurInvoer` en vult `werk_uur` (`werk/routes.mjs:10`); de timer kan een werkitem dragen (`uren.mjs:907`).
- Mail (`mail/werk.mjs`): boekt tijd op een gesprek via `uurInvoer` (`mail/werk.mjs:115-119`).
- Notities en Wispr: gebruiken `projectUitTitel` (`notities.mjs:9`, `wispr/lezer.mjs:24`); `uren.mjs` importeert `voorbereidingUuid` uit `notities.mjs` (`uren.mjs:11`).
- Dag, Vandaag, Team, Kantoor, Kantoorscherm, Wie is waar, Amex, Klanten, Verslag en Scherm gebruiken `PRIVE`, `REIS`, `fysiekePlek`, `agendaSuggesties`, `projectVoorstellen` of `teBeoordelen` uit `uren.mjs` (zie `inventaris/01-modules.md` en de importregels, onder meer `vandaag/open.mjs:11`, `dag/kern.mjs:7`, `kantoor/bronnen.mjs:12`, `amex/amex.mjs:214`). Omgekeerd importeert `uren.mjs` uit `dag/voorbereiding.mjs`, `dag/kern.mjs`, `vandaag/dag.mjs` en `learning/dagplan.mjs` (`uren.mjs:233`, `uren.mjs:426`, `uren.mjs:468`, `uren.mjs:631`).
- Vandaag: de vragen op Open (soort `uurvraag`) komen uit `GET /api/urenvoorstel?vragen=1` (`vandaag/open.mjs:362-365`, `app.js:7749`).
- Learning: de startdatum, het dagplan en de keurder van een stagiair (`server.mjs:678`, `uren.mjs:629`, `uren.mjs:775`).
- Seizoen en Werk: hun pushmeldingen worden in de Uren-app aangezet (`urenapp/routes.mjs:434`, `urenapp/routes.mjs:442`); `mail/mailronde.mjs:21` gebruikt `isWerkdag` uit de herinnering.
- Kantoor: de feedbackknop schrijft via `POST /api/feedback` (`urenapp/urenapp.js:1613`).
- Home: de kaart Vorm leest `GET /api/uren` en `GET /api/weken` (`app.js:3798-3812`).

**Extern**

- Google Agenda: afspraken lezen van de eigen agenda, via `agenda.mjs` (niet gelezen); erheen gaat niets vanuit deze module (`uren.mjs:414`).
- Google OAuth: de koppeling per medewerker (`uren.mjs:1014-1020`, `uren.mjs:1046`).
- Routeberekening: via `GET /api/ritafstand` van de module Ritten (`vertrekadres.mjs:74`); niet gelezen.
- Web Push: de herinnering via `stuurPush` (`urenapp/herinnering.mjs:61`).
- Taalmodel: Zeg het stuurt de zin, de datum en de projectlijst naar het model (`urenapp/routes.mjs:295`, `server.mjs:949`).
- Spraakherkenning van de browser in de Uren-app (`urenapp/urenapp.js:1260-1267`).

**Claude (MCP)**

- De lokale koppeling `mcp.mjs`: `uren_projecten` (`mcp.mjs:53`), `uren_lezen` (`mcp.mjs:69`), `uren_overzicht` (`mcp.mjs:77`), `uren_schrijven` (`mcp.mjs:82`); een dunne laag over de routes van deze module, alleen lezen en nieuwe regels schrijven (`mcp.mjs:1-6`).
- De Team-MCP `urenmcp/mcp.mjs` (andere module): `mijn_projecten`, `mijn_week_lezen`, `uren_schrijven`, `uur_wijzigen`, `reis_schrijven` (`inventaris/08-mcp-tools.md`, regels 63-67).

## 10. Offline en toestellen

Er zijn twee mechanismen, elk met eigen regels.

**Uren-app (`urenapp/offline.js`, `urenapp/sw.js`), achter `uren.offline`.**

- De schakelaar: de app vraagt `GET /api/urenoffline` bij de start en onthoudt het antwoord op het toestel (`urenapp/urenapp.js:1687-1690`, `urenapp/offline.js:81-83`). Uit: de kopieën gaan weg; wat nog wacht blijft en wordt verstuurd (`urenapp/offline.js:83`).
- Op het toestel (`localStorage`, voorvoegsel `uren.off.`): `k:<pad>` is een kopie, `r:<sleutel>` een item van de wachtrij, `wie` het account, `aan` de schakelaar (`urenapp/offline.js:53-60`).
- De kopie: alleen de paden in `KOPIE` (`/api/ik`, `/api/lijsten`, `/api/urenbij`, de week van `uren`, `weken`, `ritten`, `urenvoorstel` met `geboekt=1`, `urenkopie`, `urenreis`) (`urenapp/offline.js:25-28`). Uit de antwoorden gaan tarieven, bedragen van ritten en alles van de lijsten behalve id, naam en actief weg; `gebruikers` wordt leeg (`urenapp/offline.js:35-42`). Een kopie ouder dan 14 dagen gaat bij de start weg (`urenapp/offline.js:89`). Meldt de server een ander account, dan gaan de kopieën van het vorige weg (`urenapp/offline.js:88`).
- Zonder verbinding: een `GET` valt terug op de kopie van precies dat pad (`urenapp/offline.js:111`, `urenapp/urenapp.js:41`); het scherm toont de tijd van de oudste kopie in beeld (`urenapp/offline.js:66`, `urenapp/urenapp.js:196-197`). Een week zonder kopie is leeg met een melding en schrijven kan wel (`urenapp/urenapp.js:283-285`). Een foutpagina met status 502 tot 530 zonder JSON telt als geen verbinding (`urenapp/urenapp.js:54`).
- De wachtrij: alleen `POST /api/urenstuk` en `POST /api/urenvoorstel` (`urenapp/offline.js:30`). Het item staat op het toestel voor het verzoek vertrekt met stand `onderweg` (`urenapp/offline.js:117-122`); zonder antwoord wordt het `wacht` met dezelfde sleutel (`urenapp/offline.js:126-132`); bij `navigator.onLine === false` wacht het meteen (`urenapp/urenapp.js:43`). Op een voorstel waar al een antwoord op wacht komt geen tweede (`urenapp/offline.js:120`, `urenapp/urenapp.js:42`).
- Versturen (`speel`, `urenapp/offline.js:143-180`): bij het `online`-event, bij de start, elke 30.000 ms zolang iets wacht en bij terug in beeld (`urenapp/urenapp.js:1707-1709`, `urenapp/urenapp.js:1668`); ook met de knop Nu versturen (`urenapp/urenapp.js:205`). Eerst vraagt de app wie er is aangemeld; bij een ander account gaat er niets weg (`urenapp/offline.js:149-155`) en laadt de app opnieuw (`urenapp/urenapp.js:180`). De uitslag per antwoord staat in `uitslag` (`urenapp/offline.js:44-50`): aangekomen wordt `verstuurd` en blijft staan tot een verse week het uur toont (`urenapp/offline.js:172`, `urenapp/offline.js:98-108`); een serverfout, 408 of 429 blijft wachten zonder de rest op te houden (`urenapp/offline.js:156`, `urenapp/offline.js:174`); een weigering wordt `fout` met de reden en de hele inhoud, met Opnieuw en Weggooien (`urenapp/offline.js:176`, `urenapp/urenapp.js:201-203`); een geweigerde Nee op een voorstel vervalt en het scherm meldt dat (`urenapp/offline.js:175`, `urenapp/urenapp.js:184`). Een Nee die bij een uur hoort gaat pas weg als dat uur er is (`urenapp/offline.js:160`).
- Botsing: de server schrijft geen tweede uur voor een voorstel dat al geboekt of beantwoord is (`urenapp/routes.mjs:119-127`); een stuk in een intussen ingediende week wordt geweigerd door het weekslot en blijft als `fout` staan; twee keer hetzelfde uur aanpassen geeft bij de tweede een weigering op `row_version` `[alleen documentatie]` (`CLAUDE.md:2208-2209`).
- Niet offline: weghalen, Zoals gisteren, de reisvraag achteraf, Ik ben bij en Klaar, indienen en intrekken, bonnen (`urenapp/offline.js:19`, `urenapp/urenapp.js:213`).
- De schil (`urenapp/sw.js`): alleen als de cache `dzt-uren-aan` bestaat bewaart de werker de pagina en haar onderdelen in `dzt-uren-1` (`urenapp/sw.js:8-18`); netwerk eerst, de cache als terugval bij geen netwerk, na 3000 ms zonder antwoord of bij status 502 tot 530 (`urenapp/sw.js:54-62`); `/api/` gaat nooit via de cache (`urenapp/sw.js:30`).

**Command (`app.js`).** Zie URN-42: een lokale kopie per gebruiker en een wachtrij voor `POST`, `PUT` en `DELETE` op `/api/uren` (`app.js:5096`).

## 11. Herkomst

| Datum | Wie | Soort (besluit, gezegd, gevraagd) | Wat | Bron |
|---|---|---|---|---|
| 12 oktober 2026 | Dennie | besluit | Admin en manager keuren goed en nooit de eigen week; normuren uit Harvest; de agendaweergave komt nu; kosttarieven alleen voor admin en finance | `docs/module-1-uren-opdracht.md` (Besluiten voor de start); `uren.mjs:4-5`; `migraties/009-uren-week.sql:2-3` |
| 13 oktober 2026 | Dennie | gezegd | "mag de agenda wel overnemen als tijd" | `uren.mjs:524` |
| 14 oktober 2026 | Dennie | gevraagd | "check even of je een uren import functie kan maken voor csv / excel format"; keuzes: eigen uren, een admin voor iedereen, vrij formaat met kolommen op naam | `urenimport.mjs:2-3` |
| 16 oktober 2026 | Dennie | gezegd | "mijn week hoeft een ander niet goed te keuren hoor trouwens kwa uren" | `uren.mjs:768-769`; `CLAUDE.md` (Uren: weekroute) |
| 16 oktober 2026 | Dennie | besluit | Een werkblok of potlood van DZT Mail is "nooit als uren"; "Ja, beide" | `uren.mjs:147` |
| 22 oktober 2026 | Dennie | gezegd | "Minder input van de mens, meer automated." | `migraties/029-uren-assistent.sql:2`; `uren.mjs:558`; `CLAUDE.md` (Uren slimmer) |
| 27 oktober 2026 | Dennie | besluit | "Stagiair mét uren"; "Uren van stagiairs keurt de stagebegeleider goed, maar moet makkelijk aangepast kunnen worden naar mij" | `migraties/991-stagiair-uren.sql:2-3`; `server.mjs:325` |
| 27 oktober 2026 | Dennie | gezegd | "medewerker gaat naar kantoor of naar klanten, dus hij moet ritten kunnen invoeren makkelijk" en "iedereen moet gewoon uren invullen" | `migraties/996-urenapp.sql:3` |
| 27 oktober 2026 | Dennie | besluit | De herinnering om 17:00: "Ook ja" | `urenapp/herinnering.mjs:2`; `migraties/998-uren-herinnering.sql:1` |
| 27 oktober 2026 | Dennie | gezegd | "maak duidelijk hoe het werkt door een instructie bij de eerste keer inloggen" | `urenapp/urenapp.js:664` |
| 4 november 2026 | Dennie | gezegd | "beter de regels horizontaal hebben als een dag tijdlijn met suggesties" | `urenapp/logica.js:83`; `urenapp/urenapp.js:413-414` |
| 5 november 2026 | niet genoemd (QA) | waarneming | Drie regels van 1000 minuten op één dag gingen erdoor; daarna de grens van 24 uur per dag | `uren.mjs:62` |
| 11 november 2026 | Dennie | gezegd | "Maak t menu makkelijker om nieuwe uren in te vullen" | `app.js:906` |
| 11 november 2026 | niet genoemd | regel | Na drie foute uren van de automaat op 9 november 2026: de automaat schrijft alleen zeker en met dezelfde filters als de voorstellen | `uren.mjs:530-531`; `migraties/1153-uur-bron-agenda.sql:1-3` |
| 13 november 2026 | Edwin (gevraagd), Dennie (besluit) | gevraagd en besluit | De export van uren per project voor Excel; de projectleider mag het eigen project zien: "Ja, eigen project" | `urenapp/routes.mjs:10-11`; `urenapp/routes.mjs:205-206` |
| 16 november 2026 | Dennie | gezegd en besluit | "automatisch te vragen hoe we erheen zijn gegaan (en of we naar huis zijn gegaan of overnacht hebben)"; "Ja, volgens advies"; "eerst alleen jij, daarna het team" | `migraties/1185-reisrij.sql:1-2`; `migraties/1185-reisrij.sql:25`; `urenapp/routes.mjs:49` |
| 16 november 2026 | Dennie | gezegd | "waarom staan deze opties hier en niet in een opties tab?" | `urenapp/urenapp.js:649` |
| 17 november 2026 | Dennie | gezegd en besluit | "Ik zou graag feedback willen geven op de uren en dat zij dat dan zien"; "Volgens advies." | `migraties/1201-uren-opmerking.sql:1-2`; `uren.mjs:779` |
| 17 november 2026 | Dennie | gezegd | "T dzt portaal moet wel offline ook werken" | `migraties/1188-uren-offline.sql:1`; `urenapp/offline.js:2` |
| 17 november 2026 | Dennie | gezegd | "Voor beurzen heb ik nog geen optie" `[alleen documentatie]` | `CLAUDE.md` (Uren-app: Instellingen en de reisrij) |
| 18 november 2026 | Dennie | gezegd | "1.5 uur voor en 1.5 uur na als reistijd"; "dingen zonder tijd op de tijdlijn kunnen zetten" | `urenapp/logica.js:205`; `urenapp/logica.js:100` |
| 19 november 2026 | Jakub | gezegd (test) | Vervoer als eigen kolom in de CSV van het rapport | `urenapp/routes.mjs:275` |
| 30 november 2026 | Jona (gevraagd), Dennie (besluit) | gevraagd en besluit | Meldingen 33 en 34: agenda koppelen vanaf het portaal; de terugkeer loopt via `app.` | `uren.mjs:1015-1016`; `CLAUDE.md` (Het maatje is weg, agenda koppelen op Instellingen) |
| 2 december 2026 | Dennie | gezegd | "miss agenda view van google agenda overnemen?"; op de schets "Ja, bouwen" | `urenapp/urenapp.js:492-493`; `urenapp/urenapp.html:92` |
| 18 december 2026 | Losseny (gevraagd), Dennie (besluit) | gevraagd en besluit | Portaalfeedback 36; "Volgens advies: uren aan een PRO- of SER-nummer hangen, met totaal per taak, vóór 1 januari"; voor de WBSO-urenregistratie vanaf 1 januari 2027 | `migraties/1520-uren-per-taak.sql:1-2` |
| 19 december 2026 | Dennie | besluit | Command naar het portaal: Beoordelen en Overzicht sturen door naar `/urenapp#rapport` `[alleen documentatie]` voor het citaat; de doorverwijzing staat in de code | `CLAUDE.md` (Command naar het portaal); `app.js:121-122` |

## 12. Toetsen

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `toets.mjs` | ja (`package.json:18`) | 24 uur per dag (`toets.mjs:267`); de weekroute met rechten, dubbel indienen en gelijktijdig wijzigen (`toets.mjs:453`); de opmerking bij goedkeuren (`toets.mjs:485`); de eigen week van de eigenaar (`toets.mjs:497`); de correctie (`toets.mjs:518`); Harvest raakt geen regels van het portaal en geen vaste week (`toets.mjs:534`); tarieven en de snapshot (`toets.mjs:545`); de CSV (`toets.mjs:445`); de timer over middernacht en wintertijd (`toets.mjs:909`); agendasuggesties (`toets.mjs:933`); agenda overnemen (`toets.mjs:983`); koppelen en de automaat (`toets.mjs:1029`, `toets.mjs:1067`, `toets.mjs:1075`); de herkenning (`toets.mjs:1117`); de voorstellenroute (`toets.mjs:1198`); de assistent (`toets.mjs:1219`); de reisherkenning (`toets.mjs:1259-1396`); de import (`toets.mjs:2002`) |
| `toets-uren-reis-agenda.mjs` | ja, als invoer van `toets.mjs` (`toets.mjs:1262`) | Geen toets op zich: de agenda van 9 tot en met 11 november 2026 in de vorm van de bron |
| `urenapp/toets.mjs` | ja (`package.json:18`); los met `npm run toets:urenapp` (`package.json:158`) | De host (`urenapp/toets.mjs:45`); stuk met rit (`:108`); rapport en projectexport (`:118`, `:136`); Zoals gisteren (`:165`); voorstellen en tijdlijn (`:191`, `:196`); de rekenregels van `logica.js` (`:219-346`); Zeg het (`:349`); Ik ben bij en Klaar (`:358`); de herinnering (`:369`); weghalen (`:389`); de reisrij (`:398-583`); beurs (`:584`); offline (`:629-845`); Instellingen (`:846`); uren per taak (`:854`) |

Wat de toetsen niet dekken, voor zover te zien in de gelezen kopregels: de schermen zelf in een browser (`app.js`, `urenapp/urenapp.js`), de wachtrij van Command voor uren, de trigger voor de inbox-melding, het script `scripts/uren.mjs`. De toetsbestanden zijn niet regel voor regel gelezen; wat een blok precies beweert is `[onbekend]`.

## 13. Verschillen tussen documentatie en code

| Wat de documentatie zegt | Wat de code doet |
|---|---|
| `CLAUDE.md:1698`: plus Uren opent eerst de voorstellen (`urenSheet`) | Plus Uren opent meteen het formulier; de voorstellen laden erboven als strook. `urenSheet` opent via de knop Alle voorstellen en vanaf Open (`app.js:706-707`, `app.js:1035`, `app.js:7749`) |
| `CLAUDE.md:2162` en het commentaar op `uren.mjs:71`: een ticket hoort bij dat project, of zonder project bij dezelfde klant | Een ticket zonder project en zonder klant wordt ook geaccepteerd (`uren.mjs:93`). De keuzelijst toont zonder project alleen tickets van dezelfde klant (`urenapp/routes.mjs:171`) |
| `CLAUDE.md:2161`: één schrijver, `koppelTaak` | `POST /api/urenstuk` schrijft bij vervangen zelf in `werk_uur` en `projectstap_uur` (`urenapp/routes.mjs:157-158`); de timer schrijft zelf in `werk_uur` (`uren.mjs:907`) |
| `CLAUDE.md:211` en `uren.mjs:4-5`: tarieven lezen met `tarief.lezen` (admin en finance) | Rechten die met `tarief.` beginnen blijven alleen bij het account van de eigenaar (`server.mjs:321-322`, `server.mjs:524`) |
| `CLAUDE.md:205`: `uur.goedkeuren` voor admin en manager | Ook de rol techlead krijgt `uur.goedkeuren` (`migraties/1560-techlead-rechten.sql:28`) |
| `CLAUDE.md:216`: agenda alleen suggesties; commentaar `uren.mjs:934`: nooit automatisch boeken | Twee automaten schrijven uren uit de agenda (`uren.mjs:547`, `uren.mjs:717`); `CLAUDE.md:333` beschrijft de eerste wel |
| `CLAUDE.md:219`: de schakelaar `DZT_UREN_MEESCHRIJVEN` voor de geplande taak `harvest-week-invullen` | Niet gevonden in de `.mjs`-, `.js`-, `.json`- en `.py`-bestanden van de repo; alleen een verwijzing naar de taak in `mcp.mjs:6` `[alleen documentatie]` |
| `docs/module-1-uren-opdracht.md:31`: instelbaar of iemand zijn eigen uren mag goedkeuren | Niet instelbaar: vast in de code, met de eigenaar als enige uitzondering (`uren.mjs:771`, `uren.mjs:828`) |
| Commentaar `urenapp/urenapp.js:4`: twee schermen | Drie eigen schermen en drie uit andere modules (`urenapp/urenapp.js:1620`, `urenapp/urenapp.js:1653-1654`) |
| Commentaar `urenapp/routes.mjs:9`: wie `uur.alle.lezen` heeft ziet iedereen plus de feedback | De feedback komt alleen mee voor de eigenaar (`urenapp/routes.mjs:271`) |
| Commentaar `migraties/029-uren-assistent.sql:9`: sleutels `agenda:`, `mail:`, `linear:` | Ook `dagplan:` en `reis:` (`uren.mjs:988`) |
| `urenapp/urenapp.js:1301` verwacht `weggevallen` in het antwoord van Zeg het | De server geeft alleen `voorstellen` terug (`urenapp/routes.mjs:304`) |

Niet als verschil gevonden in de gelezen secties: de weekroute, de timer, de import, de reisrij, offline en de assistent komen op de gelezen punten overeen met de code.

## 14. Knelpunten

1. **Twee schermen met verschillende mogelijkheden voor hetzelfde uur.** Command schrijft via `POST /api/uren` met kwalificatie, meerdere dagen en voor een ander, zonder rit en zonder veld voor taak of ticket (`app.js:1063`). De Uren-app schrijft via `POST /api/urenstuk` met rit, reis en taak of ticket, zonder kwalificatie in het formulier en altijd voor zichzelf (`urenapp/urenapp.js:1124-1133`, `urenapp/routes.mjs:81-83`). Wat iemand kan vastleggen hangt dus af van het scherm.
2. **Aanpassen in de Uren-app is wissen plus opnieuw schrijven.** Het uur krijgt een nieuw id (`urenapp/routes.mjs:148-150`). De audit toont daardoor `uur.gewist` en `uur.aangemaakt` in plaats van `uur.gewijzigd`; `bron` gaat niet mee naar het nieuwe uur (`urenapp/routes.mjs:82`, `server.mjs:701`); `uur_assistent.uur_id` wordt leeg (`migraties/029-uren-assistent.sql:12`). Bij vervangen zonder `koppel` gaat de koppeling aan een ticket mee zonder nieuwe keuring, ook als het project verandert; bij een projecttaak wordt het project wel vergeleken (`urenapp/routes.mjs:157-158`).
3. **Al geboekt wordt herkend aan tekst.** Een voorstel telt als geboekt als de titel van de afspraak in een notitie op die dag voorkomt (`uren.mjs:539`, `uren.mjs:612`, `urenapp/routes.mjs:123`). Een aangepaste notitie of een korte titel die in een andere notitie staat verandert de uitkomst. Onzeker hoe vaak dit in de praktijk misgaat `[onbekend]`.
4. **De tijd van een uur staat in de notitie.** Er is geen kolom voor begin en eind; de tijdlijn leest `uu:mm–uu:mm` vooraan in de notitie of leent de tijd van de afspraak met dezelfde titel (`urenapp/logica.js:103-117`, `urenapp/logica.js:193-203`).
5. **De rit hangt met een tekstsleutel aan het uur.** `rit.agenda_id = 'uur:<id>'` zonder verwijzing in de database (`urenapp/routes.mjs:35`, `server.mjs:728`).
6. **Namen en gegevens in de code.** De reistaak wordt herkend aan de naam `travel hours` (`urenapp/routes.mjs:53-54`, `urenapp/logica.js:219-222`, `uren.mjs:287`); het eigen bedrijf aan een patroon op de klantnaam (`uren.mjs:230`); er staat een vaste regel met een klantnaam en projectnaam (`uren.mjs:298-300`), een teamlid zonder account (`uren.mjs:172`), taaknamen per trefwoord (`uren.mjs:163-170`) en het e-mailadres van de eigenaar (`server.mjs:316`). Een andere naam in de stamdata verandert het gedrag.
7. **Twee automaten voor hetzelfde doel.** `agendaAutomaat` (bron `agenda-automatisch`) en `urenAutomaat` (bron `assistent`) sluiten elkaar uit via een vlag en via `agenda_auto_run` (`uren.mjs:735-736`, `uren.mjs:705`, `uren.mjs:712`).
8. **Code achter een vlag die uit begint, met open punten.** De reisherkenning uit de agenda heeft in het commentaar drie open punten en een bekende beperking bij het paren van vluchten (`uren.mjs:457-466`).
9. **Staat in het geheugen van het proces.** De koppelpoging voor de agenda (`uren.mjs:767`) en de teller van Zeg het (`urenapp/routes.mjs:41`, `urenapp/routes.mjs:289-290`) gaan verloren bij een herstart.
10. **De rol stagiair op `app.dztechnologies.dev`.** `STAGIAIR_ROUTES` bevat geen routes van de Uren-app zoals `/api/urenstuk` (`server.mjs:327-329`), terwijl de pagina `/urenapp` daar wel wordt geserveerd (`server.mjs:1589`). Op de hosts `uren.` en het portaal geldt deze lijst niet. Of een stagiair de Uren-app ooit op `app.` opent is `[onbekend]`.
11. **Zeg het laat stukken stil vallen.** De keuring verwijdert wat niet klopt en kapt op acht stukken zonder dat de gebruiker het ziet (`urenapp/zeg.mjs:31-39`); het scherm heeft de melding al maar krijgt het getal niet (`urenapp/urenapp.js:1301`, `urenapp/routes.mjs:304`).
12. **Dezelfde regel op meerdere plekken.** De feestdagregel staat in `urenapp/logica.js:33-44` en in `mail/planblok.mjs` met de opmerking dat ze samen moeten veranderen; `waarVan` staat in `urenapp/routes.mjs:34` en `urenapp/urenapp.js:127`; de norm van 2400 minuten per week als terugval staat in `urenapp/urenapp.js:582` en `app.js:3806`.
13. **Twee offline-mechanismen met verschillende regels.** De Uren-app laat alleen `POST /api/urenstuk` en `POST /api/urenvoorstel` wachten (`urenapp/offline.js:30`); Command laat `POST`, `PUT` en `DELETE` op `/api/uren` wachten (`app.js:5096`). De opslag verschilt ook (`localStorage` tegenover IndexedDB).
14. **Twee totalen voor een week.** `uur_week.totaal_min` is het totaal bij indienen (`uren.mjs:816-820`); `GET /api/weken` geeft de som van nu, met correctieregels (`uren.mjs:798`).
15. **Een regel zonder tarief bij goedkeuren.** `TARIEF_SQL` geeft niets als er op die dag geen tarief is; de regel blijft dan zonder tarief en is vergrendeld (`uren.mjs:123-128`, `uren.mjs:783`). Of dat later elders wordt aangevuld is `[onbekend]`.
16. **De herinnering probeert het één keer.** De rij in `uren_herinnering_dag` staat er voor het versturen (`urenapp/herinnering.mjs:48`); met de stand `mislukt` komt er die dag geen nieuwe poging (`urenapp/herinnering.mjs:43`, `urenapp/herinnering.mjs:67-68`).
17. **Een tabel zonder gebruik in de gelezen code.** `app_feedback` (`migraties/996-urenapp.sql:8`) wordt door de gelezen bestanden niet gelezen of geschreven.
18. **De reisvraag met Ja legt één uur vast.** Bij een reis over meerdere dagen krijgt `uur_assistent.uur_id` alleen het eerste uur (`uren.mjs:985`).

## 15. Open vragen en niet onderzocht

Wat alleen een mens kan beantwoorden (Dennie, Losseny):

- Welke vlaggen van sectie 8 staan in productie aan? Voor wie?
- Welke rollen hebben in productie welke rechten (zie de kanttekening in `inventaris/06-rechten.md`)?
- Wordt het scherm Uren in Command nog gebruikt nu `app.` naar `/urenapp` doorstuurt? Door wie?
- Heeft iemand de agenda-automaat (`agenda_auto`) aan staan?
- Blijft de reisherkenning uit de agenda (`uren.reisvraag`) uit?
- Bestaat de geplande taak `harvest-week-invullen` met `DZT_UREN_MEESCHRIJVEN` nog?
- Wat is de bedoeling bij een ticket zonder project en zonder klant (zie sectie 13)?

Buiten de code:

- De stand van de database: aantallen uren, weken, voorstellen en toestellen.
- De plannen waar de code naar verwijst (`plannen/uren-medewerker-27okt.md`, `plannen/reisvraag-uren-16nov.md`, `plannen/portaal-offline-17nov.md`) staan niet in de repo.
- Gedrag op een echte telefoon; `CLAUDE.md:2212` zegt dat een echte iPhone of Android in vliegtuigmodus niet is getest `[alleen documentatie]`.

Niet onderzocht in de code:

- `agenda.mjs` (lezen van Google, tokens, `koppel`), `push.mjs` (`stuurPush`, `keurInschrijving`), `ritten.mjs` (keuring van de rit), `vertrekadres.mjs` (`GET /api/ritafstand`).
- `dag/kern.mjs` (`isReisinfo`, `VNR`, `LUCHTHAVEN`), `vandaag/dag.mjs` (`PRIVESPORT`), `dag/voorbereiding.mjs` (`klantVan`, `klantZoek`), `learning/dagplan.mjs` (`UREN`, `KLUSSEN`), `koppeling.mjs` (`normaliseer`).
- `harvest.mjs` (hoe de import met vergrendelde regels en vaste weken omgaat; `CLAUDE.md:202` zegt dat het slot ook daar geldt `[alleen documentatie]`), `facturen.mjs` (gebruik van `uur.factuur` en de tarieven op de regel), `payroll/`.
- `dzt-schil.js` (`dztOffline`, `h`, `vul`, `toast`, `dztKleur`), `inbox.js`, `ritten/schermen.js`.
- De toetsbestanden regel voor regel; `docs/oplevering-module-1.md`.
- Het versturen van de wachtrij in Command en de servicewerker van Command.
- `inbox_meld` en de tabel van het belletje.

## 16. Ingangen voor het vervolgonderzoek

| Functionaliteit | Functie of onderdeel | Bestand en regel |
|---|---|---|
| URN-01 | `uren`, `periode` | `server.mjs:564`, `server.mjs:557` |
| URN-02 | `'POST /api/uren'`, `uurInvoer`, `weekOpen`, `weekSlot` | `server.mjs:699`, `uren.mjs:47`, `uren.mjs:39`, `uren.mjs:33` |
| URN-03 | `'PUT /api/uren/:id'`, `wijzigbaarUur` | `server.mjs:708`, `uren.mjs:102` |
| URN-04 | `'DELETE /api/uren/:id'` | `server.mjs:721` |
| URN-05 | `koppelTaak`, `KOPPEL_SQL`, `'GET /api/urentaken'` | `uren.mjs:74`, `uren.mjs:98`, `urenapp/routes.mjs:163` |
| URN-06 | `'GET /api/weken'` | `uren.mjs:789` |
| URN-07 | `'POST /api/indienen'`, `weekInvoer`, `regelsVan`, `indienVenster` | `uren.mjs:809`, `uren.mjs:111`, `uren.mjs:118`, `app.js:1212` |
| URN-08 | `'POST /api/terugsturen'`, `terugstuurVenster` | `uren.mjs:839`, `app.js:1229` |
| URN-09 | `'POST /api/goedkeuren'`, `keurGoed`, `eigenVrij`, `keurderMag`, `TARIEF_SQL` | `uren.mjs:825`, `uren.mjs:782`, `uren.mjs:771`, `uren.mjs:774`, `uren.mjs:123` |
| URN-10 | `uur_week_inbox`, `naarWeek` | `migraties/1201-uren-opmerking.sql:5`, `urenapp/urenapp.js:1676` |
| URN-11 | `'POST /api/uren/:id/correctie'`, `correctieVenster` | `uren.mjs:855`, `app.js:1241` |
| URN-12 | `'POST /api/timer'`, `timerVenster`, `timerActie` | `uren.mjs:884`, `app.js:1258`, `app.js:837` |
| URN-13 | `'GET /api/tarieven'`, `'POST /api/tarieven'`, `toonTarieven` | `uren.mjs:913`, `uren.mjs:921`, `app.js:1607` |
| URN-14 | `'GET /api/rapport'`, de CSV-tak in de verdeler, `toonOverzicht` | `server.mjs:732`, `server.mjs:1624`, `app.js:1653` |
| URN-15 | `toonBeoordelen`, `TELLERS`, `teBeoordelen` | `app.js:1587`, `app.js:338`, `uren.mjs:1058` |
| URN-16 | `maakUrenImportRoutes`, `keurRegels`, `leesBestand`, `leesXlsx`, `leesZip`, `leesDatum`, `leesUren`, `importVenster` | `urenimport.mjs:191`, `urenimport.mjs:135`, `urenimport.mjs:119`, `urenimport.mjs:53`, `urenimport.mjs:24`, `urenimport.mjs:100`, `urenimport.mjs:110`, `app.js:614` |
| URN-17 | `'POST /api/agendakoppeling'`, `'GET /api/agendaterug'`, `agendaSectie` | `uren.mjs:1001`, `uren.mjs:1038`, `app.js:1274` |
| URN-18 | `'GET /api/agenda'`, `eigenSuggesties`, `agendaSuggesties`, `nietBij`, `PRIVE`, `fysiekePlek` | `uren.mjs:935`, `uren.mjs:407`, `uren.mjs:144`, `uren.mjs:441`, `uren.mjs:135`, `uren.mjs:140` |
| URN-19 | `projectVoorstellen`, `projectUitTitel`, `patroon`, `kaleTitel`, `TREFWOORD` | `uren.mjs:231`, `uren.mjs:217`, `uren.mjs:180`, `uren.mjs:211`, `uren.mjs:163` |
| URN-20 | `'POST /api/agenda'`, `neemAgendaOver` | `uren.mjs:947`, `uren.mjs:527` |
| URN-21 | `agendaAutomaat`, de taak `agenda-automaat`, de tak `auto` | `uren.mjs:734`, `server.mjs:2386`, `uren.mjs:1022` |
| URN-22 | `'GET /api/urenvoorstel'`, `urenVoorstellen`, `werktijd`, `dagplanVoorstellen`, `werkZonderTijd`, `urenSheet` | `uren.mjs:958`, `uren.mjs:576`, `uren.mjs:567`, `uren.mjs:628`, `uren.mjs:647`, `app.js:1133` |
| URN-23 | `'POST /api/urenvoorstel'` (tak `nee`) | `uren.mjs:988` |
| URN-24 | `reisHerkennen`, de tak `ja`, `reisVenster` | `uren.mjs:467`, `uren.mjs:971`, `app.js:1104` |
| URN-25 | `urenAutomaat`, de taak `uren-automaat` | `uren.mjs:691`, `server.mjs:2393` |
| URN-26 | `UREN_PAD`, `UREN_SCHIL`, `urenMag`, `STATISCH`, `teken`, de start | `server.mjs:239`, `server.mjs:241`, `server.mjs:242`, `server.mjs:1215`, `urenapp/urenapp.js:1649`, `urenapp/urenapp.js:1685` |
| URN-27 | `toonWeek`, `UrenLogica.gaten`, `weekKlaar`, `vorm`, `prikkels`, `tijdlijn`, `uurTijden` | `urenapp/urenapp.js:278`, `urenapp/logica.js:46`, `urenapp/logica.js:50`, `urenapp/logica.js:59`, `urenapp/logica.js:73`, `urenapp/logica.js:88`, `urenapp/logica.js:103` |
| URN-28 | `'POST /api/urenstuk'`, `schrijf`, `stukVenster`, `UrenLogica.duur`, `kmActie` | `urenapp/routes.mjs:112`, `urenapp/routes.mjs:74`, `urenapp/urenapp.js:761`, `urenapp/logica.js:11`, `urenapp/logica.js:135` |
| URN-29 | `'DELETE /api/urenstuk/:id'`, `weg` | `urenapp/routes.mjs:192`, `urenapp/routes.mjs:43` |
| URN-30 | `laatsteDag`, `'POST /api/urenkopie'`, `kopieKnop` | `urenapp/routes.mjs:97`, `urenapp/routes.mjs:177`, `urenapp/urenapp.js:401` |
| URN-31 | `voorstelRij`, `reisVan`, `UrenLogica.reisRond` | `urenapp/urenapp.js:364`, `urenapp/urenapp.js:345`, `urenapp/logica.js:208` |
| URN-32 | `'POST /api/urenzeg'`, `zegPrompt`, `keurZeg`, `zegVenster`, `micVeld` | `urenapp/routes.mjs:284`, `urenapp/zeg.mjs:13`, `urenapp/zeg.mjs:27`, `urenapp/urenapp.js:1280`, `urenapp/urenapp.js:1255` |
| URN-33 | `'POST /api/urenbij'`, `'POST /api/urenklaar'`, `bijVenster`, `klaarVenster`, `UrenLogica.bestemmingBij` | `urenapp/routes.mjs:310`, `urenapp/routes.mjs:317`, `urenapp/urenapp.js:1323`, `urenapp/urenapp.js:1362`, `urenapp/logica.js:145` |
| URN-34 | `schrijfReis`, `reisAan`, `reisTaak`, `'GET /api/urenreis'`, `UrenLogica.reisOnderweg`, `reisKm`, `reisBasis`, `reisMin`, `reistijd` | `urenapp/routes.mjs:57`, `urenapp/routes.mjs:50`, `urenapp/routes.mjs:53`, `urenapp/routes.mjs:342`, `urenapp/logica.js:232`, `urenapp/logica.js:243`, `urenapp/logica.js:254`, `urenapp/logica.js:265`, `urenapp/logica.js:278` |
| URN-35 | `'POST /api/urenreis'`, `UrenLogica.reisOpen`, `reisVraagRij` | `urenapp/routes.mjs:371`, `urenapp/logica.js:291`, `urenapp/urenapp.js:469` |
| URN-36 | `'POST /api/urenplek'` | `urenapp/routes.mjs:413` |
| URN-37 | `'GET /api/urenrapport'` (tak zonder project), `toonRapport` | `urenapp/routes.mjs:222`, `urenapp/urenapp.js:1185` |
| URN-38 | `'GET /api/urenrapport'` (tak `project`) | `urenapp/routes.mjs:204` |
| URN-39 | `urenHerinnerRonde`, `herinnerStand`, `isWerkdag`, `afwezigInAgenda`, de taak `uren-herinnering` | `urenapp/herinnering.mjs:34`, `urenapp/herinnering.mjs:20`, `urenapp/herinnering.mjs:23`, `urenapp/herinnering.mjs:75`, `server.mjs:2114` |
| URN-40 | `'POST /api/urenpush'`, `herinnerKaart`, `pushsubscriptionchange` | `urenapp/routes.mjs:436`, `urenapp/urenapp.js:1473`, `urenapp/sw.js:92` |
| URN-41 | `maakUrenOffline`, `speel`, `uitslag`, `ontdoe`, `api`, `offlineKaart`, de `fetch`-afhandeling van de werker, `muteer` (kop `x-dzt-als`) | `urenapp/offline.js:22`, `urenapp/offline.js:143`, `urenapp/offline.js:44`, `urenapp/offline.js:35`, `urenapp/urenapp.js:32`, `urenapp/urenapp.js:189`, `urenapp/sw.js:28`, `server.mjs:1144` |
| URN-42 | `WACHTBAAR`, `zonderServer`, `inWachtrij`, `metWachtrij`, `KLAARZETTEN` | `app.js:5096`, `app.js:5156`, `app.js:5173`, `app.js:5207`, `app.js:5277` |
| URN-43 | `toonInstellingen`, `vertrekVenster` | `urenapp/urenapp.js:651`, `urenapp/urenapp.js:682` |
| URN-44 | `hulpVenster`, `feedbackKnop`, `naarCommand`, `naarLearning` | `urenapp/urenapp.js:676`, `urenapp/urenapp.js:1607`, `urenapp/urenapp.js:21`, `urenapp/urenapp.js:28` |
| URN-45 | `toonUren`, `uurVenster`, `projectTaakVelden`, `portaalPlek`, `UrenLogica.dagRijen`, `tijdVeld`, `metTijden` | `app.js:656`, `app.js:912`, `app.js:851`, `app.js:117`, `urenapp/logica.js:309`, `urenapp/logica.js:186`, `urenapp/logica.js:193` |
| URN-46 | het script, `zetVlag` | `scripts/uren.mjs:14`, `scripts/uren.mjs:19` |
| Mutatielaag (alle schrijvende functionaliteiten) | `muteer`, `mutatieBeurt`, `csrf`, `audit`, `vlag`, `mag`, `rechtenNa` | `server.mjs:1134`, `server.mjs:1127`, `server.mjs:1173`, `hulp.mjs:18`, `hulp.mjs:33`, `hulp.mjs:11`, `hulp.mjs:59` |
