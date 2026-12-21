# Module: Home

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Home is de voorpagina van het portaal: op `portal.dztechnologies.dev` geeft `/` de pagina `portaal/portaal.html` (`server.mjs:1586`). De pagina toont wat de gebruiker vandaag moet doen en wat op hem wacht, met getallen uit de andere modules. Hetzelfde script is ook de router voor een reeks schermen achter een hash: Profiel, Team, Wie is waar, Feedback, Concepten, Notities, Strategie, HR, Instellingen, Werknemers, Care-klant maken, Offertes en Kansen (`portaal/portaal.js:2784-2803`). Bij de module horen verder het dashboard per groep van het menu (`#sectie/<naam>` met de leesroute `GET /api/sectie`), de knop Volgende met de leesroute `GET /api/volgende` en de pagina Kies je dashboard (`/kies`) met haar routes `GET` en `POST /api/dashboardkeuze`.

## Afbakening en bestanden

Erbij: de pagina van Home met haar drie vormen (oud, nieuw, persoonlijk), de router, alle schermen die in `portaal/portaal.js` staan, de servicewerker en het manifest van Home, de leesroutes `GET /api/sectie` en `GET /api/volgende`, de knop Volgende, de pagina `/kies` en sinds 21 december 2026 de routes van Kies je dashboard (`kantoor/dashboardkeuze.mjs`) met hun toets.

Niet erbij (zie [koppelingen](koppelingen.md)): de routes waar de schermen op lezen en schrijven. Home heeft zelf de twee leesroutes en de twee routes van Kies je dashboard; elk ander getal en elke andere schrijfactie loopt via een route van een andere module. Ook niet erbij: het menu, het thema, `dztOffline`, de vensters voor ticket, zoeken, feedback en check-in (module Schil, `dzt-schil.js`), de inbox (`inbox.js`) en `schilwerker.js`.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `portaal/portaal.js` | Home, de router en alle schermen achter een hash | 2827 |
| `portaal/portaal.html` | De pagina van Home met eigen CSS | 682 |
| `portaal/sw.js` | De servicewerker van Home: push tonen, de schil bewaren | 30 |
| `portaal/portaal.webmanifest` | Het manifest voor het beginscherm | 16 |
| `portaal/toets.mjs` | Toets van het portaaladres, de offline-hulp, de datumkiezer, de weg-rij en meer | 627 |
| `sectie/sectie.mjs` | De leesroute `GET /api/sectie` met haar rekenhulpen | 182 |
| `sectie/toets.mjs` | Toets van de leesroute zonder database | 114 |
| `volgende/volgende.mjs` | De leesroute `GET /api/volgende` en de functie `stapels` | 52 |
| `volgende/toets.mjs` | Toets van `stapels` en van de kleurregel uit `dzt-schil.js` | 23 |
| `kies/kies.html` | De pagina Kies je dashboard met eigen CSS | 72 |
| `kies/scherm.js` | Het scherm van Kies je dashboard | 143 |
| `kantoor/dashboardkeuze.mjs` | De routes van Kies je dashboard: `GET` en `POST /api/dashboardkeuze`, `keurBorden`, `telling` | 68 |
| `kantoor/toets-dashboardkeuze.mjs` | Toets van de routes van Kies je dashboard | 59 |
| `server.mjs` | Het portaaladres en zijn slot, de statische paden, de aansluiting van de twee routes, de velden `portaal_offline`, `homeDagproef`, `command`, `kansen` en `teambord` in `GET /api/ik` | 2411 (deel) |
| `dzt-schil.js` | `dztSecties`, de link op de groepsnaam, de knop Volgende | 1428 (deel) |
| `scripts/uren.mjs` | De opdracht `home` voor de persoonlijke Home | 79 (deel) |
| `migraties/1194-portaal-offline.sql` | De flags `portaal.offline` en `portaal.offline.team` | 8 |
| `toets.mjs` | Het veld `homeDagproef` | 3108 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:81-82` (imports), `server.mjs:259-268` en `server.mjs:276` (het portaaladres en `portaalMag`), `server.mjs:284` (`GET /api/volgende` voor de eigenaar op het portaal), `server.mjs:662-672` (velden in `GET /api/ik`), `server.mjs:1055-1059` (aansluiting van de routes), `server.mjs:124`, `server.mjs:645` en `server.mjs:1022` (de routes van Kies je dashboard), `server.mjs:1194-1195` en `server.mjs:1224` (statische paden), `server.mjs:1586` (`/` wordt `/portaal`); `dzt-schil.js:660-700`, `dzt-schil.js:907-915`, `dzt-schil.js:1019-1047`. De namen `/api/sectie`, `/api/volgende`, `homeDagproef` en `dzt-home-skin` komen in `app.js` en `werk/scherm.js` niet voor (gezocht in alle `.js`- en `.mjs`-bestanden). `portaalPlek` in `app.js`, dat schermen van Command naar een plek in het portaal stuurt, is niet gelezen.

Gelezen, helemaal: `sectie/sectie.mjs`, `volgende/volgende.mjs`, `volgende/toets.mjs`, `kies/kies.html`, `kies/scherm.js`, `portaal/sw.js`, `portaal/portaal.webmanifest`, `migraties/1194-portaal-offline.sql`, `migraties/1326-dashboardkeuze.sql`; `portaal/portaal.js` regels 1-1300 volledig; op 21 december 2026 `kantoor/dashboardkeuze.mjs` en `kantoor/toets-dashboardkeuze.mjs`.

Gelezen, deels: `portaal/portaal.js` regels 1300-2482 en 2710-2827 tot 210 à 520 tekens per regel (lange regels zijn aan het eind afgekapt), regels 2483-2715 alleen het commentaar, de koppen van functies en de aanroepen van routes; `portaal/portaal.html` regels 1-12, 284-288 en 670-682; `portaal/toets.mjs` en `sectie/toets.mjs` (de koppen van de blokken); `server.mjs` (de regels hierboven en 300-312, 1345, 1401-1404, 1550-1552, 1575-1592); `dzt-schil.js` (de regels hierboven); `scripts/uren.mjs` (10-12, 38-71); `learning/stof.mjs:334-341`; `fit/routes.mjs:17`; `toets.mjs` (238-250); `CLAUDE.md` (2255-2262, 3523-3540, 3871-3880 en zoeken op de namen van de module).

Niet gelezen: de CSS in `portaal/portaal.html` (regels 13-283 en 289-669); de routes van andere modules waar de schermen op leunen; `inbox.js`, `mailweergave.js`, `schilwerker.js`; `docs/command-naar-portaal-19dec.md` (alleen gezocht, niets over `sectie`, `#offertes` of `#kansen` gevonden); de plannen in `plannen/` waar het commentaar naar verwijst (die staan niet in de repo).

Onderwerpen zonder bestand: `achtergrondtaken.md` ontbreekt, omdat de module geen achtergrondtaak op de server heeft (geen `elke(...)` voor `sectie`, `volgende` of `portaal` in `server.mjs`); de klokken in de browser staan in [flags en instellingen](flags-en-instellingen.md).

## Wie mag wat

Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Iedereen die op het portaaladres binnenkomt | Home, Instellingen, een sectie waarvan hij onderdelen mag openen | `portaal/portaal.js:2799-2803`, `server.mjs:276` |
| Iedereen behalve het agent-account en de rollen partner, marketing, klant en finance | Kies je dashboard: de eigen keuze lezen, opslaan en intrekken; de eigenaar ook de telling | `kantoor/dashboardkeuze.mjs:14`, `kantoor/dashboardkeuze.mjs:35`, `kantoor/dashboardkeuze.mjs:40-47` |
| De rollen partner, marketing en klant | Geen Home in het menu; geen tab Uren | `dzt-schil.js:662`, `dzt-schil.js:664`, `portaal/portaal.js:2771` |
| De rollen finance, partner, marketing en klant | Geen Team, Wie is waar of Learning in het menu; geen tab Learning | `dzt-schil.js:661`, `dzt-schil.js:684`, `portaal/portaal.js:2771` |
| `uur.eigen` | De urenkaart, Je dag, de agendakaart in Instellingen, de tegel Uren in de sectie Werk | `portaal/portaal.js:255-261`, `portaal/portaal.js:1893`, `sectie/sectie.mjs:64` |
| `werk.gebruiken` of `werk.eigen` | Mijn werk op Home, Wacht op jou, Deze week, Onderweg, de tab Service, de tegel Service in de sectie Werk | `portaal/portaal.js:257`, `portaal/portaal.js:268`, `portaal/portaal.js:2771`, `sectie/sectie.mjs:62-65` |
| `werk.gebruiken` | + Ticket, Doorzetten, Projecten die aandacht vragen, het eerstvolgende project, de supportdienst, de tegel Projecten in de sectie Werk | `portaal/portaal.js:479`, `portaal/portaal.js:1170`, `portaal/portaal.js:370`, `portaal/portaal.js:237`, `portaal/portaal.js:253`, `sectie/sectie.mjs:66-67` |
| De rollen stagiair, partner en marketing | Geen Projecten die aandacht vragen en geen eerstvolgende project, ook met `werk.gebruiken` | `portaal/portaal.js:237`, `portaal/portaal.js:370` |
| `rit.overzicht` | De tegel Ritten en bonnen met getal in de sectie Bedrijf | `sectie/sectie.mjs:137` |
| `offerte.lezen` zonder `command` | Het scherm Offertes | `portaal/portaal.js:2796`, `dzt-schil.js:677` |
| `deal.lezen` met de flag `sales.eigen_pipeline`, niet de eigenaar | Het scherm Kansen | `server.mjs:666`, `portaal/portaal.js:2797` |
| Het veld `teambord` in `GET /api/ik` | Het teambord, de eigen modus en de Morning sync op Team | `server.mjs:667`, `portaal/portaal.js:1413` |
| `cc.eigenaar` plus `command` (de eigenaar) | De rustige Home, de nieuwe vorm met wisselknop, Besluiten, de blokken Team en bedrijf, Geld, de zaken uit Open | `portaal/portaal.js:252`, `portaal/portaal.js:385`, `portaal/portaal.js:475` |
| Het veld `command` in `GET /api/ik` (het account van de eigenaar, niet de agent) | Feedback, Strategie, Concepten, Notities, Voorbereiden, HR, Werknemers, Care-klant maken, toegang tot het klantportaal, de knop Volgende | `server.mjs:669`, `portaal/portaal.js:2789-2802`, `portaal/portaal.js:1902`, `dzt-schil.js:1040` |
| De eigenaar (met `cc.eigenaar` en het e-mailadres van de eigenaar, niet de agent) | `GET /api/volgende`; de secties Sales en Communicatie; Geld en Notities in `GET /api/sectie` | `volgende/volgende.mjs:29`, `sectie/sectie.mjs:46-47`, `sectie/sectie.mjs:68`, `sectie/sectie.mjs:134-135` |
| De eigenaar met de flag `home.dagproef.account:<id>` op zijn eigen id | De persoonlijke Home | `server.mjs:672`, `portaal/portaal.js:496` |
| Het agent-account (`ik.agent`) | Geen `GET /api/sectie`, geen `GET /api/volgende`, geen `command` | `sectie/sectie.mjs:43`, `volgende/volgende.mjs:29`, `server.mjs:669` |
| Met `portaal.offline`: de eigenaar; het team met `portaal.offline.team` of de sleutel per account | Home zonder verbinding | `server.mjs:664` |

De schermen keuren aan de kant van de browser; elke route keurt zelf opnieuw. Die keuring staat bij de module van de route.

## Functionaliteiten

Eén bestand per functionaliteit, in vijf groepen onder `functionaliteiten/`:

- `home/` (HOM-01 tot en met HOM-36): de pagina Home, haar vormen, offline, de servicewerker en het manifest.
- `schermen/` (HOM-37 tot en met HOM-58): de andere schermen in `portaal/portaal.js`, achter een hash.
- `sectie/` (HOM-59 tot en met HOM-66): de Home per sectie en het dashboard per onderdeel.
- `volgende/` (HOM-67 en HOM-68): de stapels en de knop Volgende.
- `kies/` (HOM-69 tot en met HOM-71): Kies je dashboard.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| HOM-01 | Het portaal openen: de pagina, de router en de tabbalk | aan | [hom-01-het-portaal-openen.md](functionaliteiten/home/hom-01-het-portaal-openen.md) |
| HOM-02 | Home ververst zichzelf stil | aan | [hom-02-home-ververst-zichzelf-stil.md](functionaliteiten/home/hom-02-home-ververst-zichzelf-stil.md) |
| HOM-03 | De kaart Volgende met Doorgaan | aan | [hom-03-de-kaart-volgende-met-doorgaan.md](functionaliteiten/home/hom-03-de-kaart-volgende-met-doorgaan.md) |
| HOM-04 | Uren op Home: vandaag, de weekmeter en de vorm | aan | [hom-04-uren-op-home.md](functionaliteiten/home/hom-04-uren-op-home.md) |
| HOM-05 | Tegels per module met een getal | aan; niet in de rustige Home van de eigenaar | [hom-05-tegels-per-module.md](functionaliteiten/home/hom-05-tegels-per-module.md) |
| HOM-06 | Je dag: de afspraken van vandaag als tijdlijn | aan | [hom-06-je-dag-tijdlijn.md](functionaliteiten/home/hom-06-je-dag-tijdlijn.md) |
| HOM-07 | Vandaag te doen: één lijst op belang | aan | [hom-07-vandaag-te-doen.md](functionaliteiten/home/hom-07-vandaag-te-doen.md) |
| HOM-08 | Wacht op jou | aan | [hom-08-wacht-op-jou.md](functionaliteiten/home/hom-08-wacht-op-jou.md) |
| HOM-09 | Deze week: deadlines in de komende zeven dagen | aan | [hom-09-deze-week.md](functionaliteiten/home/hom-09-deze-week.md) |
| HOM-10 | Postvak op Home | aan voor het team; niet in de rustige Home | [hom-10-postvak-op-home.md](functionaliteiten/home/hom-10-postvak-op-home.md) |
| HOM-11 | Seizoen: de ranglijst op Home | aan voor het team; niet in de rustige Home | [hom-11-seizoen-ranglijst-op-home.md](functionaliteiten/home/hom-11-seizoen-ranglijst-op-home.md) |
| HOM-12 | Nieuws op Home lezen | aan voor het team; niet in de rustige Home | [hom-12-nieuws-op-home.md](functionaliteiten/home/hom-12-nieuws-op-home.md) |
| HOM-13 | Mijn todo's: een eigen lijst | aan | [hom-13-mijn-todos.md](functionaliteiten/home/hom-13-mijn-todos.md) |
| HOM-14 | Een ticket afhandelen vanaf Home | aan | [hom-14-een-ticket-afhandelen-vanaf-home.md](functionaliteiten/home/hom-14-een-ticket-afhandelen-vanaf-home.md) |
| HOM-15 | Weghalen in één beweging: de weg-rij met Ongedaan | aan | [hom-15-de-weg-rij-met-ongedaan.md](functionaliteiten/home/hom-15-de-weg-rij-met-ongedaan.md) |
| HOM-16 | Een zaak uit Open als blad, met Al gedaan en Later | aan | [hom-16-een-zaak-als-blad.md](functionaliteiten/home/hom-16-een-zaak-als-blad.md) |
| HOM-17 | Het mailgesprek in het blad lezen | aan | [hom-17-het-mailgesprek-in-het-blad.md](functionaliteiten/home/hom-17-het-mailgesprek-in-het-blad.md) |
| HOM-18 | Projecten die aandacht vragen | aan | [hom-18-projecten-die-aandacht-vragen.md](functionaliteiten/home/hom-18-projecten-die-aandacht-vragen.md) |
| HOM-19 | Het eerstvolgende project in uitvoering | aan | [hom-19-het-eerstvolgende-project.md](functionaliteiten/home/hom-19-het-eerstvolgende-project.md) |
| HOM-20 | Wie deze week de supportmeldingen heeft | aan | [hom-20-supportdienst-van-de-week.md](functionaliteiten/home/hom-20-supportdienst-van-de-week.md) |
| HOM-21 | Waar ben je vandaag: de eigen aanwezigheid zetten | aan | [hom-21-waar-ben-je-vandaag.md](functionaliteiten/home/hom-21-waar-ben-je-vandaag.md) |
| HOM-22 | Meldingen op dit toestel aanzetten | aan | [hom-22-meldingen-op-dit-toestel-aanzetten.md](functionaliteiten/home/hom-22-meldingen-op-dit-toestel-aanzetten.md) |
| HOM-23 | Snel een ticket maken en zoeken vanaf Home | aan | [hom-23-ticket-maken-en-zoeken-vanaf-home.md](functionaliteiten/home/hom-23-ticket-maken-en-zoeken-vanaf-home.md) |
| HOM-24 | Besluiten: wat alleen de eigenaar kan beslissen | aan | [hom-24-besluiten.md](functionaliteiten/home/hom-24-besluiten.md) |
| HOM-25 | Team en bedrijf voor de eigenaar: wat vastloopt | aan | [hom-25-team-en-bedrijf-voor-de-eigenaar.md](functionaliteiten/home/hom-25-team-en-bedrijf-voor-de-eigenaar.md) |
| HOM-26 | Documenten en klaargezette PDF's bij de afspraken | aan | [hom-26-documenten-bij-de-afspraken.md](functionaliteiten/home/hom-26-documenten-bij-de-afspraken.md) |
| HOM-27 | Voorstellen bij Wacht op jou | aan | [hom-27-voorstellen-bij-wacht-op-jou.md](functionaliteiten/home/hom-27-voorstellen-bij-wacht-op-jou.md) |
| HOM-28 | Geld op Home | aan | [hom-28-geld-op-home.md](functionaliteiten/home/hom-28-geld-op-home.md) |
| HOM-29 | Nieuwe en oude Home: twee vormen met een wisselknop | aan; de nieuwe vorm alleen voor de eigenaar | [hom-29-nieuwe-en-oude-home.md](functionaliteiten/home/hom-29-nieuwe-en-oude-home.md) |
| HOM-30 | De persoonlijke Home: Focus en Overzicht | achter de flag `home.dagproef.account:<id>` | [hom-30-de-persoonlijke-home.md](functionaliteiten/home/hom-30-de-persoonlijke-home.md) |
| HOM-31 | Het eigen menu van de persoonlijke Home | achter de flag `home.dagproef.account:<id>` | [hom-31-het-menu-van-de-persoonlijke-home.md](functionaliteiten/home/hom-31-het-menu-van-de-persoonlijke-home.md) |
| HOM-32 | Feedback en check-in als regels op Home | aan | [hom-32-feedback-en-check-in-op-home.md](functionaliteiten/home/hom-32-feedback-en-check-in-op-home.md) |
| HOM-33 | Offline: Home op het toestel en de werkers klaarzetten | achter de flag `portaal.offline` (beginwaarde false) | [hom-33-offline-home-en-de-werkers.md](functionaliteiten/home/hom-33-offline-home-en-de-werkers.md) |
| HOM-34 | De servicewerker van Home: pushmeldingen tonen en de schil bewaren | aan als de werker is geregistreerd (zie HOM-33) | [hom-34-de-servicewerker-van-home.md](functionaliteiten/home/hom-34-de-servicewerker-van-home.md) |
| HOM-35 | Het portaal op het beginscherm | aan | [hom-35-het-portaal-op-het-beginscherm.md](functionaliteiten/home/hom-35-het-portaal-op-het-beginscherm.md) |
| HOM-36 | De schakelaar van de persoonlijke Home zetten op de server | aan (een commando op de server) | [hom-36-de-schakelaar-van-de-persoonlijke-home.md](functionaliteiten/home/hom-36-de-schakelaar-van-de-persoonlijke-home.md) |
| HOM-37 | Het eigen profiel wijzigen | aan | [hom-37-het-eigen-profiel-wijzigen.md](functionaliteiten/schermen/hom-37-het-eigen-profiel-wijzigen.md) |
| HOM-38 | Het profiel van een collega lezen | aan | [hom-38-het-profiel-van-een-collega.md](functionaliteiten/schermen/hom-38-het-profiel-van-een-collega.md) |
| HOM-39 | Team: iedereen, het teambord, de eigen modus en de Morning sync | aan; het bord achter het veld `teambord` in `/api/ik` | [hom-39-team-teambord-en-morning-sync.md](functionaliteiten/schermen/hom-39-team-teambord-en-morning-sync.md) |
| HOM-40 | Wie is waar | aan | [hom-40-wie-is-waar.md](functionaliteiten/schermen/hom-40-wie-is-waar.md) |
| HOM-41 | Feedback van het team beoordelen | aan | [hom-41-feedback-van-het-team-beoordelen.md](functionaliteiten/schermen/hom-41-feedback-van-het-team-beoordelen.md) |
| HOM-42 | Een publicatie van Codex goed- of afkeuren | aan; het effect hangt af van de schakelaar `codex.publicatie` | [hom-42-een-publicatie-van-codex-goed-of-afkeuren.md](functionaliteiten/schermen/hom-42-een-publicatie-van-codex-goed-of-afkeuren.md) |
| HOM-43 | Nieuwe klant? beslissen | aan | [hom-43-nieuwe-klant-beslissen.md](functionaliteiten/schermen/hom-43-nieuwe-klant-beslissen.md) |
| HOM-44 | Care-klant maken: het doorloopmenu | aan | [hom-44-care-klant-maken.md](functionaliteiten/schermen/hom-44-care-klant-maken.md) |
| HOM-45 | AI-werknemers volgen | aan | [hom-45-ai-werknemers-volgen.md](functionaliteiten/schermen/hom-45-ai-werknemers-volgen.md) |
| HOM-46 | Instellingen en de eigen agenda koppelen | aan | [hom-46-instellingen-en-agenda-koppelen.md](functionaliteiten/schermen/hom-46-instellingen-en-agenda-koppelen.md) |
| HOM-47 | Toegang tot het klantportaal beheren vanuit Instellingen | aan | [hom-47-toegang-tot-het-klantportaal-beheren.md](functionaliteiten/schermen/hom-47-toegang-tot-het-klantportaal-beheren.md) |
| HOM-48 | Concepten: mailvoorstellen in Gmail zetten, aanpassen of weghalen | aan | [hom-48-concepten-mailvoorstellen.md](functionaliteiten/schermen/hom-48-concepten-mailvoorstellen.md) |
| HOM-49 | Concepten: voorstellen van het Kantoor met Ja of Nee | aan | [hom-49-concepten-voorstellen-van-het-kantoor.md](functionaliteiten/schermen/hom-49-concepten-voorstellen-van-het-kantoor.md) |
| HOM-50 | Concepten in Gmail versturen, aanpassen, verwijderen en herstellen | aan | [hom-50-concepten-in-gmail.md](functionaliteiten/schermen/hom-50-concepten-in-gmail.md) |
| HOM-51 | Oude systeemconcepten uit Gmail verwijderen | aan | [hom-51-oude-systeemconcepten-verwijderen.md](functionaliteiten/schermen/hom-51-oude-systeemconcepten-verwijderen.md) |
| HOM-52 | Notities: de lijst en zoeken | aan | [hom-52-notities-de-lijst-en-zoeken.md](functionaliteiten/schermen/hom-52-notities-de-lijst-en-zoeken.md) |
| HOM-53 | Een notitie schrijven en bijwerken | aan | [hom-53-een-notitie-schrijven.md](functionaliteiten/schermen/hom-53-een-notitie-schrijven.md) |
| HOM-54 | Voorbereiden per klant | aan | [hom-54-voorbereiden-per-klant.md](functionaliteiten/schermen/hom-54-voorbereiden-per-klant.md) |
| HOM-55 | Strategie lezen en doorzoeken | aan | [hom-55-strategie-lezen.md](functionaliteiten/schermen/hom-55-strategie-lezen.md) |
| HOM-56 | HR: een map per medewerker | aan | [hom-56-hr-een-map-per-medewerker.md](functionaliteiten/schermen/hom-56-hr-een-map-per-medewerker.md) |
| HOM-57 | Offertes lezen zonder knoppen | aan | [hom-57-offertes-lezen.md](functionaliteiten/schermen/hom-57-offertes-lezen.md) |
| HOM-58 | Kansen lezen zonder knoppen | achter de flag `sales.eigen_pipeline` | [hom-58-kansen-lezen.md](functionaliteiten/schermen/hom-58-kansen-lezen.md) |
| HOM-59 | Een Home per sectie: tegels per groep van het menu | aan | [hom-59-een-home-per-sectie.md](functionaliteiten/sectie/hom-59-een-home-per-sectie.md) |
| HOM-60 | Het dashboard per onderdeel: de leesroute en haar poort | aan | [hom-60-de-leesroute-van-het-dashboard.md](functionaliteiten/sectie/hom-60-de-leesroute-van-het-dashboard.md) |
| HOM-61 | De sectie Werk: uren, service, projecten en notities | aan | [hom-61-de-sectie-werk.md](functionaliteiten/sectie/hom-61-de-sectie-werk.md) |
| HOM-62 | De sectie Sales: kansen, offertes en orders | aan | [hom-62-de-sectie-sales.md](functionaliteiten/sectie/hom-62-de-sectie-sales.md) |
| HOM-63 | De sectie Bedrijf: geld, marketing en ritten | aan | [hom-63-de-sectie-bedrijf.md](functionaliteiten/sectie/hom-63-de-sectie-bedrijf.md) |
| HOM-64 | De sectie Communicatie: de werklijst en de concepten | aan | [hom-64-de-sectie-communicatie.md](functionaliteiten/sectie/hom-64-de-sectie-communicatie.md) |
| HOM-65 | De sectie Team: het leerplan van vandaag | aan | [hom-65-de-sectie-team.md](functionaliteiten/sectie/hom-65-de-sectie-team.md) |
| HOM-66 | Grafieken en de kleine lijn op een tegel | aan | [hom-66-grafieken-en-de-kleine-lijn.md](functionaliteiten/sectie/hom-66-grafieken-en-de-kleine-lijn.md) |
| HOM-67 | De stapels die op de eigenaar wachten lezen | aan | [hom-67-de-stapels-lezen.md](functionaliteiten/volgende/hom-67-de-stapels-lezen.md) |
| HOM-68 | De knop Volgende in de kop van het portaal | aan | [hom-68-de-knop-volgende.md](functionaliteiten/volgende/hom-68-de-knop-volgende.md) |
| HOM-69 | Kies je dashboard: vijftien vormen van hetzelfde bord bekijken | aan als pagina; geen ingang in het menu gevonden | [hom-69-vijftien-borden-bekijken.md](functionaliteiten/kies/hom-69-vijftien-borden-bekijken.md) |
| HOM-70 | De eigen keuze van borden opslaan of intrekken | aan als pagina; geen ingang in het menu gevonden; aangevuld met de route op 21 december 2026 | [hom-70-de-keuze-opslaan-of-intrekken.md](functionaliteiten/kies/hom-70-de-keuze-opslaan-of-intrekken.md) |
| HOM-71 | De telling van de keuzes voor de eigenaar | aan als pagina; geen ingang in het menu gevonden; aangevuld met de route op 21 december 2026 | [hom-71-de-telling-voor-de-eigenaar.md](functionaliteiten/kies/hom-71-de-telling-voor-de-eigenaar.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Tabellen en eenheden | [gegevens.md](gegevens.md) |
| Wat de module altijd afdwingt of nooit doet | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Flags, vaste grenzen, klokken en wat op het toestel staat | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Andere modules, extern en Claude | [koppelingen.md](koppelingen.md) |
| Offline en toestellen | [offline-en-toestellen.md](offline-en-toestellen.md) |
| Besluiten en wie wat zei | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen | [open-vragen.md](open-vragen.md) |

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"alles klopt"* op het advies van Claude): `kantoor/dashboardkeuze.mjs` en `kantoor/toets-dashboardkeuze.mjs` gaan van de module kantoor-hulp naar deze module, omdat het scherm `kies/` al hier stond. De toewijzing in `scripts/indeling.py` is aangepast. De routes zijn op 21 december 2026 beschreven in [HOM-70](functionaliteiten/kies/hom-70-de-keuze-opslaan-of-intrekken.md) (de eigen keuze) en [HOM-71](functionaliteiten/kies/hom-71-de-telling-voor-de-eigenaar.md) (de telling); KTH-35 en KTH-36 in kantoor-hulp verwijzen nu hierheen. De tabel, de rechten, de koppelingen, de toets en het knelpunt over de stagiair zijn in de bestanden van deze module bijgewerkt.
