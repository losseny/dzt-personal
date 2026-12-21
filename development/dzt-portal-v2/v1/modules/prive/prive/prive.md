# Module: Privé (alleen de eigenaar)

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

**Afspraak voor deze module:** van Groei, Fit, Verbouwing, Financiën en Strategie staat hier alleen wat het scherm kan en wie erbij
mag. De inhoud (leerstof, boeken, coachzinnen, trainingsplan, doelen, bedragen, de voorwaarden van de investeringspoort, het panel
en de besluiten) is niet overgenomen, ook niet waar die hard in de code staat. Daar staat alleen de vindplaats.

## Wat het is

Vijf onderdelen die alleen voor de eigenaar van het portaal bestaan: Fit 2027 (trainingsplan, afvinken, check-in en een coach per
push), Verbouwing (een kanbanbord voor één woning), Groei (een roadmap met coach en gewoontetracker, een dagelijks leertraject en een
leiderschapsrapport per week en maand), Financiën (een financieel dashboard met begroting, prognose en investeringspoort) en Strategie
(strategische vragen, paneladvies en besluiten). Fit, Verbouwing, Groei en Financiën staan in Command (`app.js`, groep Privé in Alles,
`app.js:564-567`, `app.js:561`); Strategie staat op het portaal (`/portaal#strategie`, `portaal/portaal.js:2790`). Voor ieder ander,
ook een andere admin en de agent, geven de routes 404.

## Afbakening en bestanden

Erbij: de routes, schermen, achtergrondtaken en MCP-tools van de vijf onderdelen; het slot van de eigenaar en de schakelaars; de
uitsluiting van privé uit de bedrijfsback-up voor zover de onderdelen die regelen.

Niet erbij (zie [koppelingen](koppelingen.md)): de CEO-route in Learning die het leerscherm toont (`learning.js`, `learning/ceo.mjs`,
module Learning); de gedeelde leermotor `leren/motor.mjs` (module Learning); de bank, Amex, facturen, offertes en inkoop waar Financiën
uit leest (modules Bank en Amex, Facturen, Offertes, Inkoop); het pushsysteem (module Achtergrond en AI); de agenda en Je dag
(module Vandaag en dag); de board-tips (module Kantoor-motor); het menu van de schil (module Schil); `backup.mjs` en de andere
scripts in `scripts/` (module Uitrol en bewaking); de MCP-server zelf (module Assistent en gesprek).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `fit/routes.mjs` | Routes van Fit, het slot van de eigenaar (`isFitEigenaar`) en de vlag `cc.fit` | 59 |
| `fit/kern.mjs` | Regels van Fit zonder I/O: plan keuren, afvinken, check-in, agenda-stand, weekstand | 156 |
| `fit/opslag.mjs` | Opslag van Fit met een eigen transactie en RLS per handeling | 149 |
| `fit/agenda.mjs` | Agenda-waarneming vormgeven en vastleggen | 35 |
| `fit/coach.mjs` | De Fit-coach (push) en de agenda-waarneming als taak | 144 |
| `fit/coachkern.mjs` | Regels van de coach: momenten, stille uren, keuring van de tekst, keuze van de zin | 564 |
| `fit/proefplan.mjs` | Een verzonnen plan voor toets en proef | 97 |
| `fit/toets.mjs` | Moduletoets Fit | 210 |
| `verbouwing/routes.mjs` | Routes en regels van Verbouwing | 178 |
| `verbouwing/toets.mjs` | Moduletoets Verbouwing | 120 |
| `groei/routes.mjs` | Routes van de groeiroute (roadmap, kompas, fasen, stappen, afvinken, tracker) | 238 |
| `groei/start.mjs` | Beginroute, plaatjes, coachzinnen en coachvragen (inhoud niet overgenomen) | 206 |
| `groei/beelden/*.svg` | Veertien plaatjes van de fasen | 14 bestanden |
| `groei/leren.mjs` | Dagelijks leren: routes, weekbatch met model, keuring, vraag over een stuk, eigen boeken | 693 |
| `groei/leerlijnen.mjs` | Pijlers, leerlijnen, vormen en de canon (inhoud niet overgenomen) | 174 |
| `groei/route.mjs` | De leerroute van drie maanden (inhoud niet overgenomen) | 190 |
| `groei/boek_lees.py` | Hoofdstukken uit een eigen PDF of EPUB halen | 126 |
| `groei/rapport.mjs` | Het leiderschapsrapport: taak, model, keuring, push en de leesroute | 259 |
| `groei/rapport-toets.mjs` | Toets van de pure delen van het rapport | 23 |
| `groei/toets.mjs` | Moduletoets Groei en Dagelijks leren | 589 |
| `financien/routes.mjs` | Routes van Financiën, het lezen van de bronnen, de kwartaalstand voor de board | 210 |
| `financien/kern.mjs` | Het rekenwerk van het dashboard, elk getal met bron | 427 |
| `financien/scherm.js` | Het scherm `#financien` en de korte kaart op Je dag | 241 |
| `financien/toets.mjs` | Moduletoets Financiën | 329 |
| `strategie/routes.mjs` | Routes van Strategie | 80 |
| `strategie/kern.mjs` | Keuring van een vraag, de Notion-tekst lezen, de vaste prompt (inhoud niet overgenomen) | 95 |
| `strategie/toets.mjs` | Moduletoets Strategie | 127 |
| `scripts/fit.mjs` | `npm run fit`: de schakelaar van Fit zetten of de stand lezen (PRV-02) | 41 |
| `scripts/verbouwing.mjs` | `npm run verbouwing`: de schakelaar van Verbouwing zetten of de stand lezen (PRV-02) | 12 |
| `scripts/groei.mjs` | `npm run groei`: de schakelaars van Groei, de weekbatch of het rapport meteen draaien en boeken inlezen (PRV-02) | 155 |
| `scripts/strategie.mjs` | `npm run strategie -- import`: de vragen, adviseurs en documenten uit het Notion-archief overnemen (PRV-43) | 69 |
| `migraties/502-fit.sql`, `503-fit-coach.sql` | Schema `personal_fit`, vlaggen van Fit en de coach | 159, 9 |
| `migraties/602-verbouwing.sql` | Schema `personal_verbouwing`, vlag | 61 |
| `migraties/605-groei.sql`, `607-groei-leren.sql`, `608-groei-antwoord.sql`, `609-groei-leren-vraag.sql`, `1010-groei-rapport.sql` | Schema `personal_groei`, vlaggen | 74, 76, 4, 23, 24 |
| `migraties/941-financien.sql` | Schema `finance`, vlag | 87 |
| `migraties/1297-strategie.sql` | Tabellen `strategie_*` en rechten | 54 |
| `server.mjs` | Aansluiting van de routes, `/api/ik`, `AGENT_NOOIT`, `PORTAAL_EIGENAAR_ROUTES`, `ZONDER_BON`, statische bestanden en vier achtergrondtaken | 2411 (deel) |
| `app.js` | Schermen Fit, Verbouwing en Groei; menu; Leren vandaag; de rapportkaart | 10624 (deel) |
| `portaal/portaal.js` | Het scherm Strategie en Financiën kort op Home | 2827 (deel) |
| `mcp-tools.mjs` | De MCP-tools van Groei, leren, Financiën en Strategie | 708 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:56`, `server.mjs:71-76`, `server.mjs:153`,
`server.mjs:195`, `server.mjs:287`, `server.mjs:305`, `server.mjs:392`, `server.mjs:656-665`, `server.mjs:963`, `server.mjs:982-993`,
`server.mjs:1002`, `server.mjs:1008-1011`, `server.mjs:1116`, `server.mjs:1198`, `server.mjs:1208-1209`, `server.mjs:1621`,
`server.mjs:2050-2057`, `server.mjs:2242-2252`; `app.js:172`, `app.js:251-253`, `app.js:368`, `app.js:561-567`, `app.js:3642`,
`app.js:3774`, `app.js:9244-9273`, `app.js:9275-9354`, `app.js:9355-9813`, `app.js:9815-9894`; `portaal/portaal.js:180`,
`portaal/portaal.js:2483-2522`, `portaal/portaal.js:2790`; `dzt-schil.js:687`, `dzt-schil.js:691`; `mcp-tools.mjs:466-609`.

Gelezen, helemaal: `fit/routes.mjs`, `fit/kern.mjs`, `fit/opslag.mjs`, `fit/agenda.mjs`, `fit/coach.mjs`, `fit/proefplan.mjs`,
`verbouwing/routes.mjs`, `groei/routes.mjs`, `financien/routes.mjs`, `strategie/routes.mjs`, `strategie/kern.mjs`,
`groei/rapport-toets.mjs`, de tien migraties hierboven (op de regels over tabellen, rechten en vlaggen).

Gelezen, deels: `fit/coachkern.mjs` (1-97, 223-227, 350-359, 475-500 en de koppen); `groei/leren.mjs` (1-60, 233-300, 354-693 en de
koppen); `groei/rapport.mjs` (1-45, 80-130, 183-259 en de koppen); `financien/kern.mjs` (1-140, 225-250, 365-427 en de koppen);
`financien/scherm.js` (1-64, 88-241); `groei/start.mjs`, `groei/route.mjs`, `groei/leerlijnen.mjs`, `groei/boek_lees.py` (alleen de
kop en de namen van de exports, om de inhoud niet over te nemen); de toetsbestanden (de koppen van de blokken); `server.mjs`, `app.js`,
`portaal/portaal.js`, `dzt-schil.js`, `mcp-tools.mjs` (de regels die het zoeken op de namen van deze module opleverde);
`CLAUDE.md:615-700`, `CLAUDE.md:3430-3450`; `scripts/fit.mjs`, `scripts/groei.mjs`, `scripts/strategie.mjs`, `scripts/verbouwing.mjs`
(koppen); `backup.mjs` (regels over `personal_`).

Niet gelezen: de inhoud van `groei/start.mjs`, `groei/route.mjs`, `groei/leerlijnen.mjs`, `strategie/kern.mjs:10-12` en
`financien/kern.mjs:18-23` (privé-inhoud, afspraak van deze module); `fit/coachkern.mjs:98-350` en `400-475` (de opbouw van de
coachtekst); `groei/leren.mjs:60-230` (keuring en prompt in detail); `leren/motor.mjs`, `learning.js`, `learning/ceo.mjs` (module
Learning); `groei/beelden/*.svg`; `docs/` (geen document over deze onderdelen gevonden met zoeken op de routes en tabellen).

## Wie mag wat

| Rol of recht | Wat mag deze rol | Vindplaats |
|---|---|---|
| De eigenaar: recht `cc.eigenaar` én e-mailadres gelijk aan `EIGENAAR` (`isFitEigenaar`) | Alles in de vijf onderdelen, zolang de schakelaar van het onderdeel aan staat | `fit/routes.mjs:17`; gebruikt in `fit/routes.mjs:23`, `verbouwing/routes.mjs:40`, `groei/routes.mjs:64`, `groei/leren.mjs:516`, `financien/routes.mjs:93`, `strategie/routes.mjs:20`, `server.mjs:991` |
| Iedereen anders, ook een andere admin | Niets: de routes geven 404 `onbekend` | dezelfde regels |
| Het agent-account (koppeling op afstand) | Niets: `AGENT_NOOIT` sluit `groei`, `leren`, `lerenkort`, `fit`, `fitexport`, `verbouwing`, `financien`, `financienkort`, `financienhistorie` en `strategie` uit; `groeirapport` staat niet in `AGENT_ROUTES` | `server.mjs:392-393`, `server.mjs:380`, `server.mjs:1542` |
| De eigenaar in het eigen gesprek (lokale stdio-MCP) | De tools van Groei, leren, Financiën en Strategie | `mcp.mjs:274`, `mcp-tools.mjs:69-73` |
| De eigenaar op het portaal | Strategie en Financiën kort; de route van Strategie en `financienkort` staan in `PORTAAL_EIGENAAR_ROUTES` | `server.mjs:287`, `server.mjs:305` |

Financiën en Strategie weigeren in de route zelf ook `ik.agent` (`financien/routes.mjs:93`, `strategie/routes.mjs:20`); Fit,
Verbouwing, Groei en leren doen dat in de route niet en leunen op `AGENT_NOOIT` [gecontroleerd].

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`, verdeeld over acht submappen: `algemeen/`, `fit/`, `verbouwing/`,
`groei/` (de roadmap), `groei-leren/` (dagelijks leren), `groei-rapport/` (het leiderschapsrapport), `financien/` en `strategie/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PRV-01 | Toegang en menu van de privé-onderdelen | aan | [prv-01-toegang-en-menu.md](functionaliteiten/algemeen/prv-01-toegang-en-menu.md) |
| PRV-02 | De privé-schakelaars zetten met een script | aan (script) | [prv-02-schakelaars-zetten-met-een-script.md](functionaliteiten/algemeen/prv-02-schakelaars-zetten-met-een-script.md) |
| PRV-03 | Fit: plan en weekstand bekijken | flag `cc.fit` (false) | [prv-03-plan-en-weekstand-bekijken.md](functionaliteiten/fit/prv-03-plan-en-weekstand-bekijken.md) |
| PRV-04 | Fit: een training afvinken | flag `cc.fit` (false) | [prv-04-een-training-afvinken.md](functionaliteiten/fit/prv-04-een-training-afvinken.md) |
| PRV-05 | Fit: de dagelijkse check-in | flag `cc.fit` (false) | [prv-05-dagelijkse-check-in.md](functionaliteiten/fit/prv-05-dagelijkse-check-in.md) |
| PRV-06 | Fit: gegevens exporteren | flag `cc.fit` (false) | [prv-06-gegevens-exporteren.md](functionaliteiten/fit/prv-06-gegevens-exporteren.md) |
| PRV-07 | Fit: het trainingsplan inlezen | geen ingang buiten toets en proef | [prv-07-trainingsplan-inlezen.md](functionaliteiten/fit/prv-07-trainingsplan-inlezen.md) |
| PRV-08 | Fit: de coach per push in de ochtend en de avond | flags `cc.fit`, `cc.push.fit-ochtend`, `cc.push.fit-avond` (alle false) | [prv-08-coach-per-push.md](functionaliteiten/fit/prv-08-coach-per-push.md) |
| PRV-09 | Fit: agenda-waarneming van de gekoppelde trainingen | flag `cc.fit` (false) | [prv-09-agenda-waarneming.md](functionaliteiten/fit/prv-09-agenda-waarneming.md) |
| PRV-10 | Verbouwing: het bord bekijken en de woning beginnen | flag `cc.verbouwing` (false) | [prv-10-bord-bekijken-en-woning-beginnen.md](functionaliteiten/verbouwing/prv-10-bord-bekijken-en-woning-beginnen.md) |
| PRV-11 | Verbouwing: stappen beheren | flag `cc.verbouwing` (false) | [prv-11-stappen-beheren.md](functionaliteiten/verbouwing/prv-11-stappen-beheren.md) |
| PRV-12 | Verbouwing: kaarten beheren | flag `cc.verbouwing` (false) | [prv-12-kaarten-beheren.md](functionaliteiten/verbouwing/prv-12-kaarten-beheren.md) |
| PRV-13 | Groei: de route bekijken en starten | flag `cc.groei` (false) | [prv-13-route-bekijken-en-starten.md](functionaliteiten/groei/prv-13-route-bekijken-en-starten.md) |
| PRV-14 | Groei: het kompas | flag `cc.groei` (false) | [prv-14-het-kompas.md](functionaliteiten/groei/prv-14-het-kompas.md) |
| PRV-15 | Groei: fasen beheren | flag `cc.groei` (false) | [prv-15-fasen-beheren.md](functionaliteiten/groei/prv-15-fasen-beheren.md) |
| PRV-16 | Groei: stappen lezen en beheren | flag `cc.groei` (false) | [prv-16-stappen-lezen-en-beheren.md](functionaliteiten/groei/prv-16-stappen-lezen-en-beheren.md) |
| PRV-17 | Groei: een punt van de afvinklijst vinken | flag `cc.groei` (false) | [prv-17-afvinklijst-vinken.md](functionaliteiten/groei/prv-17-afvinklijst-vinken.md) |
| PRV-18 | Groei: de gewoontetracker | flag `cc.groei` (false) | [prv-18-gewoontetracker.md](functionaliteiten/groei/prv-18-gewoontetracker.md) |
| PRV-19 | Groei: de coach van de dag en Formuleer met de coach | flag `cc.groei` (false) | [prv-19-coach-van-de-dag.md](functionaliteiten/groei/prv-19-coach-van-de-dag.md) |
| PRV-20 | Groei en leren in het eigen gesprek (MCP) | flag `cc.groei` (false); leren ook `groei.leren` (false) | [prv-20-groei-in-het-gesprek.md](functionaliteiten/groei/prv-20-groei-in-het-gesprek.md) |
| PRV-21 | Leren: het traject bekijken en een stuk lezen | flags `cc.groei` en `groei.leren` (false); scherm in Learning | [prv-21-traject-bekijken-en-stuk-lezen.md](functionaliteiten/groei-leren/prv-21-traject-bekijken-en-stuk-lezen.md) |
| PRV-22 | Leren: gelezen, antwoord, oordeel en herhaling | flags `cc.groei` en `groei.leren` (false) | [prv-22-gelezen-antwoord-oordeel-herhaling.md](functionaliteiten/groei-leren/prv-22-gelezen-antwoord-oordeel-herhaling.md) |
| PRV-23 | Leren: eigen boeken toevoegen en weghalen | flags `cc.groei` en `groei.leren` (false) | [prv-23-eigen-boeken.md](functionaliteiten/groei-leren/prv-23-eigen-boeken.md) |
| PRV-24 | Leren: een vraag stellen over een stuk | flags `cc.groei` en `groei.leren` (false) | [prv-24-vraag-over-een-stuk.md](functionaliteiten/groei-leren/prv-24-vraag-over-een-stuk.md) |
| PRV-25 | Leren: een denkblok van 30 minuten inplannen | flags `cc.groei` en `groei.leren` (false) | [prv-25-denkblok-inplannen.md](functionaliteiten/groei-leren/prv-25-denkblok-inplannen.md) |
| PRV-26 | Leren vandaag: de korte kaart | flags `cc.groei` en `groei.leren` (false) | [prv-26-leren-vandaag-kort.md](functionaliteiten/groei-leren/prv-26-leren-vandaag-kort.md) |
| PRV-27 | Leren: de weekbatch maakt de stukken | flags `cc.groei` en `groei.leren` (false) | [prv-27-weekbatch.md](functionaliteiten/groei-leren/prv-27-weekbatch.md) |
| PRV-28 | Het leiderschapsrapport maken | flag `groei.rapport` (false) | [prv-28-rapport-maken.md](functionaliteiten/groei-rapport/prv-28-rapport-maken.md) |
| PRV-29 | Rapporten lezen | flag `cc.groei` (false) | [prv-29-rapporten-lezen.md](functionaliteiten/groei-rapport/prv-29-rapporten-lezen.md) |
| PRV-30 | Financiën: het dashboard bekijken | flag `cc.financien` (true) | [prv-30-dashboard-bekijken.md](functionaliteiten/financien/prv-30-dashboard-bekijken.md) |
| PRV-31 | Financiën: instellingen zetten | flag `cc.financien` (true) | [prv-31-instellingen-zetten.md](functionaliteiten/financien/prv-31-instellingen-zetten.md) |
| PRV-32 | Financiën: de begroting zetten en het voorstel overnemen | flag `cc.financien` (true) | [prv-32-begroting.md](functionaliteiten/financien/prv-32-begroting.md) |
| PRV-33 | Financiën: de investeringspoort afvinken | flag `cc.financien` (true) | [prv-33-investeringspoort.md](functionaliteiten/financien/prv-33-investeringspoort.md) |
| PRV-34 | Financiën: terugkerende posten markeren | flag `cc.financien` (true) | [prv-34-terugkerend-markeren.md](functionaliteiten/financien/prv-34-terugkerend-markeren.md) |
| PRV-35 | Financiën: historie uit Excel of CSV inlezen | flag `cc.financien` (true) | [prv-35-historie-inlezen.md](functionaliteiten/financien/prv-35-historie-inlezen.md) |
| PRV-36 | Financiën kort op Je dag en op Home | flag `cc.financien` (true) | [prv-36-financien-kort.md](functionaliteiten/financien/prv-36-financien-kort.md) |
| PRV-37 | Financiën: de kwartaalstand voor de board | flag `cc.financien` (true); de board heeft een eigen vlag | [prv-37-kwartaalstand-voor-de-board.md](functionaliteiten/financien/prv-37-kwartaalstand-voor-de-board.md) |
| PRV-38 | Financiën in het eigen gesprek (MCP) | flag `cc.financien` (true) | [prv-38-financien-in-het-gesprek.md](functionaliteiten/financien/prv-38-financien-in-het-gesprek.md) |
| PRV-39 | Strategie: vragen, besluiten en documenten lezen en zoeken | aan (geen flag) | [prv-39-strategie-lezen-en-zoeken.md](functionaliteiten/strategie/prv-39-strategie-lezen-en-zoeken.md) |
| PRV-40 | Strategie: een vraag vastleggen | aan (geen flag); geen knop op het scherm | [prv-40-vraag-vastleggen.md](functionaliteiten/strategie/prv-40-vraag-vastleggen.md) |
| PRV-41 | Strategie: een besluit zetten of een vraag aanpassen | aan (geen flag); geen knop op het scherm | [prv-41-besluit-zetten.md](functionaliteiten/strategie/prv-41-besluit-zetten.md) |
| PRV-42 | Strategie in het eigen gesprek (MCP) | aan (geen flag) | [prv-42-strategie-in-het-gesprek.md](functionaliteiten/strategie/prv-42-strategie-in-het-gesprek.md) |
| PRV-43 | Strategie: import uit het Notion-archief | aan (script) | [prv-43-import-uit-notion-archief.md](functionaliteiten/strategie/prv-43-import-uit-notion-archief.md) |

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

Geen bestand `offline-en-toestellen.md`: de onderdelen hebben geen offline-kopie of wachtrij. Financiën en Leren vandaag houden hun
gegevens juist buiten de lokale kopie (`financien/scherm.js:5`, `app.js:9664`); dat staat in [regels-en-grenzen](regels-en-grenzen.md).

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/fit.mjs` | `uitrol-en-bewaking` | 2 | 1 |
| `scripts/groei.mjs` | `uitrol-en-bewaking` | 4 | 1 |
| `scripts/strategie.mjs` | `uitrol-en-bewaking` | 1 | 1 |
| `scripts/verbouwing.mjs` | `uitrol-en-bewaking` | 1 | 1 |
