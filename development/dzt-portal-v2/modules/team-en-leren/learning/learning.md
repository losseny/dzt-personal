# Module: Learning

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

DZT Learning is de leeromgeving voor stagiairs en lerenden en de kennisbank voor het hele team. Een stagiair volgt een vaste route van weken met leerteksten (geschreven door een model, gekeurd in code) en opdrachten op het testsysteem, leest Week 0, levert in, beantwoordt vragen en krijgt een dagplan dat urenvoorstellen geeft; zijn begeleider en de eigenaar zien de voortgang, beoordelen en kijken mee. Daarnaast losse opdrachten, de stageopdrachten van school met een PDF en een herinnering via push. De kennisbank (procedures, troubleshooting, handleidingen) is te lezen, te doorzoeken, zelf of met AI aan te passen, met scripts en een export voor offline. Learning staat op `learning.dztechnologies.dev`, als `/learning` op het portaal en op `app.dztechnologies.dev` (`server.mjs:231-235`, `server.mjs:268`, `server.mjs:1211`). In de map `leren/` staat de leermotor die Learning deelt met het leertraject in Groei.

## Afbakening en bestanden

Erbij: het leerdeel (routes, Week 0, onboarding, stuk, vragen, inleveren, beoordelen, losse opdrachten, stage, dagplan, herinnering, meekijken, urenkeurder), de lesstof-batch en de weekronde, de kennisbank met bijlagen en export, de vaste link van een artikel, de schil `learning.html` en `learning.js` en de gedeelde leermotor `leren/motor.mjs`.

Niet erbij (zie [koppelingen](koppelingen.md)): de urenvoorstellen en de goedkeuring zelf (Uren), de stagepool en Mijn werk (Service), Je dag, nieuws, het doel van de week en het seizoen (Profiel en team), Home in het portaal (Home), het menu en de offline-hulp `dztOffline` (Schil), de MCP-tool `learning_status` en Vraag DZT (Assistent en gesprek), de kennistools van de team-MCP (Team-MCP), het leertraject in Groei en de inhoud van de CEO-route (Privé), het pushsysteem en de AI-route (Achtergrond en AI).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `learning/routes.mjs` | Alle routes van het leerdeel: poort, overzicht, stuk, meekijken, stage-PDF, foto, status, Vraag erover en push; daarnaast `POST /api/learning` met negentien handelingen | 703 |
| `learning/stof.mjs` | Lesstof: prompt, keuring, batch, filmpjes, vijf vragen, Vraag erover, weekronde, `inLearning` | 564 |
| `learning/route.mjs` | De vier routes als data, bronnen, reis, sessieplaatjes | 713 |
| `learning/kennis.mjs` | De kennisbank: lezen, schrijven, plaatjes, vragen, export, bijlagen, laatste Notion-import | 525 |
| `learning/kennis-aanpassen.mjs` | Aanpassen met de AI, met foto's en PDF | 207 |
| `learning/kennis-export.mjs` | De offline HTML en de zip | 109 |
| `learning/dagplan.mjs` | Het dagplan van de stagiair | 146 |
| `learning/extra.mjs` | De losse opdrachten als data en de AI-controle | 257 |
| `learning/stage.mjs` | De stageopdrachten als data en het stageverslag | 405 |
| `learning/welkom.mjs` | Week 0 en de onboarding-checklist als data | 89 |
| `learning/push.mjs` | De herinneringsronde | 64 |
| `learning/ceo.mjs` | De CEO-route als reis | 48 |
| `learning/link.mjs` | De vaste link van een kennisartikel | 11 |
| `learning/sw.js` | Servicewerker: herinnering en schil | 59 |
| `learning/learning.webmanifest` | Manifest voor het beginscherm | 15 |
| `learning/beelden/` | Dertien eigen svg's | |
| `leren/motor.mjs` | De gedeelde leermotor | 151 |
| `learning.html` | De pagina met de eigen CSS | 135 |
| `learning.js` | De schil van Learning | 1309 |
| `learning/toets.mjs` | Moduletoets | 1211 |
| `learning/toets-aanpassen.mjs` | Toets van Aanpassen | 90 |
| `server.mjs` | Hosts, `LEARNING_PAD`, `stagiairMag`, `AGENT_ROUTES`, de routes ingehangen, `GET /api/learningceo`, `/kennis/<id>`, statische paden, `ZONDER_BON`, grenzen per verzoek, twee achtergrondtaken | 2411 (deel) |
| `scripts/learning.mjs` | De opdrachtregel (volgens de indeling bij Uitrol en bewaking) | 147 (deel) |
| Migraties van het schema `learning` en de kennisbank | Zie [gegevens](gegevens.md) | |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:78-92` (imports), `server.mjs:229-235` (host en paden), `server.mjs:276-277` (portaal), `server.mjs:324-337` (stagiair), `server.mjs:385` (agent), `server.mjs:412-428` (identiteit), `server.mjs:640-642` (watchtower), `server.mjs:673-678` (`GET /api/ik`), `server.mjs:1012-1036` (routes en `GET /api/learningceo`), `server.mjs:1116`, `server.mjs:1137` (bon), `server.mjs:1183-1185` (CSP), `server.mjs:1210-1213`, `server.mjs:1246` (statisch), `server.mjs:1328-1333`, `server.mjs:1578-1589` (host), `server.mjs:1621` (grenzen), `server.mjs:2100-2111`, `server.mjs:2233-2240` (taken). In `app.js` alleen links en Je dag (module Command); in `dzt-schil.js` het menu en de offline-hulp (module Schil).

Gelezen, helemaal: `learning/routes.mjs`, `learning/stof.mjs`, `learning/kennis.mjs`, `learning/kennis-aanpassen.mjs`, `learning/kennis-export.mjs`, `learning/dagplan.mjs`, `learning/welkom.mjs`, `learning/push.mjs`, `learning/ceo.mjs`, `learning/link.mjs`, `learning/sw.js`, `learning/learning.webmanifest`, `leren/motor.mjs`, `learning.html`, `learning.js` (behalve de icoondefinities `learning.js:100-114`), de migraties 961, 984, 991, 992, 993, 994, 995, 997, 999, 1001, 1002, 1003, 1008, 1009, 1011, 1015, 1043, 1052, 1085, 1110, 1209, 1312 en 1415.

Gelezen, deels: `learning/route.mjs` (1-60, 536-545, 640-713 en de koppen van de weken); `learning/extra.mjs` (1-30, 200-257 en de regels met ids, deelnemers en beoordelaars); `learning/stage.mjs` (1-28, 78-100, 318-405); `scripts/learning.mjs` (1-140); `server.mjs` (de regels hierboven); `learning/toets.mjs` en `learning/toets-aanpassen.mjs` (de kopregels van de blokken); `migraties/1105-inbox-breed.sql` (1-80); `CLAUDE.md` (1092, 1900-1920, 2044-2054, 2253-2400 op Learning gezocht, 2680-2688, 3130); `docs/ARCHITECTURE.md:45`, `docs/FRONTEND_BACKEND_CONTRACT.md:59-70`; `dzt-schil.js` (246, 653-690, 1295-1312); `app.js` (256-258, 552, 590, 1298-1412 op Learning gezocht); `portaal/portaal.js` (op Learning gezocht); `uren.mjs:624-631`, `uren.mjs:772-777`; `mcp-tools.mjs:410-422`; `urenmcp/mcp.mjs:1290-1345`; `achtergrond.mjs` (regels met `learning`); `hulp.mjs:26-30`; `fit/routes.mjs:17`.

Niet gelezen: `groei/` (Privé), `werk/stagepool.mjs`, `werk/routes.mjs`, `team/jedag.mjs` buiten de regels met `learning`, `factuur_pdf.mjs`, `push.mjs`, `ai-route.mjs`, de svg's in `learning/beelden/` en de plannen in `plannen/` (buiten de repo). Zie [open vragen](open-vragen.md).

## Wie mag wat

Welke rechten een rol in productie heeft, is `[onbekend]`. Learning werkt vooral met de relaties in `learning.profiel` en met e-mailadressen in de code, niet met rechten.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De eigenaar (`cc.eigenaar` en het e-mailadres van de eigenaar) | Alles zien behalve reflectie-antwoorden en eigen vragen; beoordelen, onboarding afvinken, taken toevoegen en weghalen, meekijken bij iedereen met een profiel, de urenkeurder zetten, alle losse opdrachten keuren; de CEO-route | `learning/routes.mjs:91`, `learning/routes.mjs:257-261`, `learning/routes.mjs:553`, `fit/routes.mjs:17`, `server.mjs:1032-1033` |
| Het e-mailadres van de eigenaar (zonder recht) | Een bijlage laten vervallen | `learning/kennis.mjs:499` |
| Iemand met een profiel (`learning.profiel`) | Zijn route, Week 0 en akkoord, stukken lezen, reflectie, vijf vragen, herhaling, Vraag erover, inleveren | `learning/routes.mjs:93`, `learning/routes.mjs:347`, `learning/routes.mjs:410`, `learning/routes.mjs:472`, `learning/routes.mjs:482` |
| Op stage of rol `stagiair` (`heeftDagplan`) | Een dagplan, afvinken, pooltaak oppakken, herinneringen | `learning/dagplan.mjs:54-56`, `learning/routes.mjs:374`, `learning/routes.mjs:636`, `learning/routes.mjs:661` |
| De begeleider (`learning.profiel.begeleider_id`) | Zijn stagiairs zien, beoordelen, onboarding afvinken, taken toevoegen en weghalen, meekijken, vijf vragen opnieuw laten controleren, de stage-PDF | `learning/routes.mjs:296`, `learning/routes.mjs:518`, `learning/routes.mjs:543`, `learning/routes.mjs:609`, `learning/routes.mjs:668-672`, `learning/routes.mjs:320`; RLS `migraties/961-learning.sql:37-40` |
| Deelnemer of beoordelaar van een losse opdracht (e-mail in de code) | Maken en inleveren, of keuren, opnieuw controleren en meekijken bij de deelnemers | `learning/routes.mjs:95-98`, `learning/routes.mjs:297`, `learning/routes.mjs:565`, `learning/routes.mjs:588`, `learning/routes.mjs:620` |
| Deelnemer van een stage (e-mail in de code) | Invullen, afvinken en de PDF | `learning/routes.mjs:76`, `learning/routes.mjs:310`, `learning/routes.mjs:531` |
| Iedereen behalve de agent | De kennisbank lezen, zoeken, schrijven, aanpassen, vragen; bijlagen lezen | `learning/kennis.mjs:357-358`, `learning/kennis-aanpassen.mjs:141` |
| Het team (`werk.gebruiken`, niet stagiair, partner, klant, finance, marketing, agent) | Bijlagen toevoegen; de export | `learning/kennis.mjs:252`, `learning/kennis.mjs:431`, `learning/kennis.mjs:476` |
| `learning.leren` (rol stagiair) | Het menu-item Learning in Command | `migraties/961-learning.sql:22`, `app.js:258` |
| De rol `stagiair` op `app.dztechnologies.dev` | Alleen Learning en zijn urenweek | `server.mjs:327-337`, `server.mjs:1589` |
| Het agent-account | Alleen `GET /api/learningstatus`; nooit beoordelen, vinken, keuren of de kennisbank | `server.mjs:385`, `learning/routes.mjs:518`, `learning/routes.mjs:543`, `learning/kennis.mjs:357` |
| Wie geen van deze is, of de flag `learning` uit | 404 | `learning/routes.mjs:8`, `learning/routes.mjs:90`, `learning/routes.mjs:100` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`, gegroepeerd per onderdeel. Behalve LRN-51 en LRN-52 staat alles ook achter de flag `learning` (beginwaarde `false`, `migraties/961-learning.sql:188-189`).

### Toegang en schil (`functionaliteiten/toegang-en-schil/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| LRN-01 | Toegang tot Learning | flag `learning` (false) | [lrn-01-toegang-tot-learning.md](functionaliteiten/toegang-en-schil/lrn-01-toegang-tot-learning.md) |
| LRN-02 | De schil en de navigatie | aan | [lrn-02-de-schil-en-de-navigatie.md](functionaliteiten/toegang-en-schil/lrn-02-de-schil-en-de-navigatie.md) |
| LRN-03 | Uitleg bij de eerste keer en Hulp en uitleg | aan | [lrn-03-uitleg-en-hulp.md](functionaliteiten/toegang-en-schil/lrn-03-uitleg-en-hulp.md) |
| LRN-04 | Learning zonder verbinding | alleen met de offline-stand van het portaal | [lrn-04-offline-in-learning.md](functionaliteiten/toegang-en-schil/lrn-04-offline-in-learning.md) |
| LRN-05 | Het overzicht lezen | aan | [lrn-05-het-overzicht-lezen.md](functionaliteiten/toegang-en-schil/lrn-05-het-overzicht-lezen.md) |

### Route en lesstof (`functionaliteiten/route-en-lesstof/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| LRN-06 | De leerroutes als data | aan | [lrn-06-leerroutes-als-data.md](functionaliteiten/route-en-lesstof/lrn-06-leerroutes-als-data.md) |
| LRN-07 | Lesstof maken: de batch per persoon | aan; opdrachtregel of weekronde | [lrn-07-lesstof-maken-de-batch.md](functionaliteiten/route-en-lesstof/lrn-07-lesstof-maken-de-batch.md) |
| LRN-08 | De weekronde: een hele week klaarzetten | aan; taak `learning-week`, voor `per_week` | [lrn-08-de-weekronde.md](functionaliteiten/route-en-lesstof/lrn-08-de-weekronde.md) |
| LRN-09 | Filmpjes bij een stuk | aan | [lrn-09-filmpjes-bij-een-stuk.md](functionaliteiten/route-en-lesstof/lrn-09-filmpjes-bij-een-stuk.md) |
| LRN-10 | Vijf vragen aanvullen bij bestaande stukken | aan; opdrachtregel | [lrn-10-vijf-vragen-aanvullen.md](functionaliteiten/route-en-lesstof/lrn-10-vijf-vragen-aanvullen.md) |

### Leren (`functionaliteiten/leren/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| LRN-11 | Het startscherm en de reis | aan | [lrn-11-startscherm-en-de-reis.md](functionaliteiten/leren/lrn-11-startscherm-en-de-reis.md) |
| LRN-12 | Een stuk lezen en op Gelezen tikken | aan | [lrn-12-een-stuk-lezen-en-gelezen.md](functionaliteiten/leren/lrn-12-een-stuk-lezen-en-gelezen.md) |
| LRN-13 | Het reflectie-antwoord bewaren | aan | [lrn-13-reflectie-bewaren.md](functionaliteiten/leren/lrn-13-reflectie-bewaren.md) |
| LRN-14 | Vijf vragen beantwoorden, insturen en de AI-controle | aan, voor stukken met vragen | [lrn-14-vijf-vragen-insturen-en-ai-controle.md](functionaliteiten/leren/lrn-14-vijf-vragen-insturen-en-ai-controle.md) |
| LRN-15 | Herhaling na 3 en 14 dagen | aan | [lrn-15-herhaling.md](functionaliteiten/leren/lrn-15-herhaling.md) |
| LRN-16 | Vraag erover | aan | [lrn-16-vraag-erover.md](functionaliteiten/leren/lrn-16-vraag-erover.md) |
| LRN-17 | Inleveren bij een opdracht | aan | [lrn-17-inleveren-bij-een-opdracht.md](functionaliteiten/leren/lrn-17-inleveren-bij-een-opdracht.md) |
| LRN-18 | Inspreken met de microfoon | aan, als de browser het kan | [lrn-18-inspreken-met-de-microfoon.md](functionaliteiten/leren/lrn-18-inspreken-met-de-microfoon.md) |

### Week 0 en onboarding (`functionaliteiten/week0-en-onboarding/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| LRN-19 | Week 0 lezen met een checkvraag | aan | [lrn-19-week-0-lezen.md](functionaliteiten/week0-en-onboarding/lrn-19-week-0-lezen.md) |
| LRN-20 | De huisregels: Gelezen en akkoord | aan | [lrn-20-huisregels-akkoord.md](functionaliteiten/week0-en-onboarding/lrn-20-huisregels-akkoord.md) |
| LRN-21 | De onboarding-checklist afvinken | aan | [lrn-21-onboarding-checklist.md](functionaliteiten/week0-en-onboarding/lrn-21-onboarding-checklist.md) |

### Dagplan en herinnering (`functionaliteiten/dagplan-en-herinnering/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| LRN-22 | Het dagplan van de stagiair | aan, voor wie op stage is | [lrn-22-het-dagplan.md](functionaliteiten/dagplan-en-herinnering/lrn-22-het-dagplan.md) |
| LRN-23 | Een taak van het dagplan afvinken | aan | [lrn-23-een-taak-afvinken.md](functionaliteiten/dagplan-en-herinnering/lrn-23-een-taak-afvinken.md) |
| LRN-24 | De begeleider voegt taken toe of haalt ze weg | aan | [lrn-24-taken-toevoegen-of-weghalen.md](functionaliteiten/dagplan-en-herinnering/lrn-24-taken-toevoegen-of-weghalen.md) |
| LRN-25 | Een taak uit de stagepool oppakken | aan | [lrn-25-een-pooltaak-oppakken.md](functionaliteiten/dagplan-en-herinnering/lrn-25-een-pooltaak-oppakken.md) |
| LRN-26 | Herinneringen op deze telefoon aan- en uitzetten | aan, alleen op `learning.dztechnologies.dev` | [lrn-26-herinneringen-op-deze-telefoon.md](functionaliteiten/dagplan-en-herinnering/lrn-26-herinneringen-op-deze-telefoon.md) |
| LRN-27 | De herinneringsronde | schaduw (flag `learning.push` false, `learning.push.schaduw` true) | [lrn-27-de-herinneringsronde.md](functionaliteiten/dagplan-en-herinnering/lrn-27-de-herinneringsronde.md) |

### Losse opdrachten en stage (`functionaliteiten/losse-opdrachten-en-stage/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| LRN-28 | Een losse opdracht maken en inleveren | aan; deelnemers in de code | [lrn-28-een-losse-opdracht-maken.md](functionaliteiten/losse-opdrachten-en-stage/lrn-28-een-losse-opdracht-maken.md) |
| LRN-29 | Een losse opdracht beoordelen | aan | [lrn-29-een-losse-opdracht-beoordelen.md](functionaliteiten/losse-opdrachten-en-stage/lrn-29-een-losse-opdracht-beoordelen.md) |
| LRN-30 | De AI-controle van een losse opdracht | aan, behalve bij `controle: false` | [lrn-30-ai-controle-van-een-losse-opdracht.md](functionaliteiten/losse-opdrachten-en-stage/lrn-30-ai-controle-van-een-losse-opdracht.md) |
| LRN-31 | De stageopdrachten van school invullen en afvinken | aan; één stage in de code | [lrn-31-stageopdrachten-invullen.md](functionaliteiten/losse-opdrachten-en-stage/lrn-31-stageopdrachten-invullen.md) |
| LRN-32 | Het stageverslag als PDF | aan | [lrn-32-het-stageverslag-als-pdf.md](functionaliteiten/losse-opdrachten-en-stage/lrn-32-het-stageverslag-als-pdf.md) |

### Begeleider en eigenaar (`functionaliteiten/begeleider-en-eigenaar/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| LRN-33 | Het overzicht per stagiair | aan | [lrn-33-het-overzicht-per-stagiair.md](functionaliteiten/begeleider-en-eigenaar/lrn-33-het-overzicht-per-stagiair.md) |
| LRN-34 | Een inlevering beoordelen | aan | [lrn-34-een-inlevering-beoordelen.md](functionaliteiten/begeleider-en-eigenaar/lrn-34-een-inlevering-beoordelen.md) |
| LRN-35 | Meekijken als een ander | aan | [lrn-35-meekijken-als.md](functionaliteiten/begeleider-en-eigenaar/lrn-35-meekijken-als.md) |
| LRN-36 | Wie de uren van een stagiair keurt | aan | [lrn-36-wie-de-uren-keurt.md](functionaliteiten/begeleider-en-eigenaar/lrn-36-wie-de-uren-keurt.md) |
| LRN-37 | De voortgang voor de koppeling en het scherm-blok | aan | [lrn-37-voortgang-voor-de-koppeling.md](functionaliteiten/begeleider-en-eigenaar/lrn-37-voortgang-voor-de-koppeling.md) |
| LRN-38 | De CEO-route van de eigenaar | aan voor de eigenaar; hangt ook aan Groei | [lrn-38-de-ceo-route-van-de-eigenaar.md](functionaliteiten/begeleider-en-eigenaar/lrn-38-de-ceo-route-van-de-eigenaar.md) |
| LRN-39 | Beheer met de opdrachtregel | aan; `profiel` weigert `basis` | [lrn-39-beheer-met-de-opdrachtregel.md](functionaliteiten/begeleider-en-eigenaar/lrn-39-beheer-met-de-opdrachtregel.md) |

### Kennisbank (`functionaliteiten/kennisbank/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| LRN-40 | De kennisbank lezen, zoeken en filteren | flag `learning.kennis` (true) | [lrn-40-de-kennisbank-lezen-en-zoeken.md](functionaliteiten/kennisbank/lrn-40-de-kennisbank-lezen-en-zoeken.md) |
| LRN-41 | Plaatjes in een artikel | flag `learning.kennis` (true) | [lrn-41-plaatjes-in-een-artikel.md](functionaliteiten/kennisbank/lrn-41-plaatjes-in-een-artikel.md) |
| LRN-42 | Nieuw artikel en Bewerken | flag `learning.kennis` (true) | [lrn-42-nieuw-artikel-en-bewerken.md](functionaliteiten/kennisbank/lrn-42-nieuw-artikel-en-bewerken.md) |
| LRN-43 | Aanpassen met de AI | flag `learning.kennis` (true) | [lrn-43-aanpassen-met-de-ai.md](functionaliteiten/kennisbank/lrn-43-aanpassen-met-de-ai.md) |
| LRN-44 | Vraag de kennisbank | flag `learning.kennis` (true) | [lrn-44-vraag-de-kennisbank.md](functionaliteiten/kennisbank/lrn-44-vraag-de-kennisbank.md) |
| LRN-45 | Scripts en bestanden lezen en downloaden | flag `learning.kennis.bijlagen` (false) | [lrn-45-bijlagen-lezen-en-downloaden.md](functionaliteiten/kennisbank/lrn-45-bijlagen-lezen-en-downloaden.md) |
| LRN-46 | Een script of bestand toevoegen of een nieuwe versie zetten | flag `learning.kennis.bijlagen` (false) | [lrn-46-een-bijlage-toevoegen.md](functionaliteiten/kennisbank/lrn-46-een-bijlage-toevoegen.md) |
| LRN-47 | Een bijlage laten vervallen | flag `learning.kennis.bijlagen` (false) | [lrn-47-een-bijlage-laten-vervallen.md](functionaliteiten/kennisbank/lrn-47-een-bijlage-laten-vervallen.md) |
| LRN-48 | De hele kennisbank exporteren voor offline | flag `learning.kennis.export` (false) | [lrn-48-de-kennisbank-exporteren.md](functionaliteiten/kennisbank/lrn-48-de-kennisbank-exporteren.md) |
| LRN-49 | Artikelen offline op het toestel | alleen met de offline-stand van het portaal | [lrn-49-artikelen-op-het-toestel.md](functionaliteiten/kennisbank/lrn-49-artikelen-op-het-toestel.md) |
| LRN-50 | De laatste import uit Notion | eenmalige opdracht op de server | [lrn-50-de-laatste-import-uit-notion.md](functionaliteiten/kennisbank/lrn-50-de-laatste-import-uit-notion.md) |
| LRN-51 | De vaste link van een kennisartikel | aan, op elk adres | [lrn-51-de-vaste-link-van-een-artikel.md](functionaliteiten/kennisbank/lrn-51-de-vaste-link-van-een-artikel.md) |

### Leermotor (`functionaliteiten/leermotor/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| LRN-52 | De gedeelde leermotor | aan | [lrn-52-de-gedeelde-leermotor.md](functionaliteiten/leermotor/lrn-52-de-gedeelde-leermotor.md) |

### Routes en waar ze staan

| Route | Bestand en regel | Functionaliteit |
|---|---|---|
| `GET /api/learning` | `learning/routes.mjs:267` | LRN-05, LRN-11, LRN-22, LRN-33 |
| `GET /api/learning/:id` | `learning/routes.mjs:274` | LRN-12, LRN-35 |
| `GET /api/learningals/:id` | `learning/routes.mjs:289` | LRN-35 |
| `GET /api/learningstagepdf` | `learning/routes.mjs:308` | LRN-32 |
| `GET /api/learningstagepdf/:id` | `learning/routes.mjs:314` | LRN-32 |
| `GET /api/learningfoto/:id` | `learning/routes.mjs:327` | LRN-17 |
| `GET /api/learningstatus` | `learning/routes.mjs:336` | LRN-37 |
| `POST /api/learning/:id/vraag` | `learning/routes.mjs:345` | LRN-16 |
| `GET /api/learningpush` | `learning/routes.mjs:372` | LRN-26 |
| `POST /api/learningpush` | `learning/routes.mjs:379` | LRN-26 |
| `POST /api/learning` (handelingen `gelezen`, `antwoord`, `herhaal`, `week0`, `akkoord`, `inleveren`, `beoordeel`, `vink`, `keurder`, `extra`, `extrakeur`, `extracontrole`, `vragen`, `vragencontrole`, `dagvink`, `dagerbij`, `dagweg`, `stagevink`, `pakop`) | `learning/routes.mjs:401` | LRN-12, LRN-13, LRN-15, LRN-19, LRN-20, LRN-17, LRN-34, LRN-21, LRN-36, LRN-28, LRN-29, LRN-30, LRN-14, LRN-23, LRN-24, LRN-31, LRN-25 |
| `GET /api/learningkennis` | `learning/kennis.mjs:374` | LRN-40 |
| `POST /api/learningkennisschrijf` | `learning/kennis.mjs:379` | LRN-42 |
| `GET /api/learningkennisbeeld` | `learning/kennis.mjs:397` | LRN-41 |
| `POST /api/learningkennisvraag` | `learning/kennis.mjs:406` | LRN-44 |
| `GET /api/learningkennisexport` | `learning/kennis.mjs:428` | LRN-48 |
| `GET /api/learningkennisbijlagen` | `learning/kennis.mjs:457` | LRN-45 |
| `GET /api/learningkennisbijlage` | `learning/kennis.mjs:464` | LRN-45 |
| `POST /api/learningkennisbijlage` | `learning/kennis.mjs:474` | LRN-46 |
| `POST /api/learningkennisbijlage/:id/vervallen` | `learning/kennis.mjs:497` | LRN-47 |
| `POST /api/learningkennisaanpassen` | `learning/kennis-aanpassen.mjs:143` | LRN-43 |
| `GET /api/learningceo` | `server.mjs:1032` | LRN-38 |
| `GET /kennis/<id>` (302) | `server.mjs:1329` | LRN-51 |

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

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven toont nog de toewijzing van het moment van schrijven. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `scripts/learning.mjs` | `uitrol-en-bewaking` | 5 | 1 |
