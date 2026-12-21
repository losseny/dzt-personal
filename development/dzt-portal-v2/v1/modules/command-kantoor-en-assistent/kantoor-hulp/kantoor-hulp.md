# Module: Kantoor-hulp

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

Domein: [Command, Kantoor en assistent](../command-kantoor-en-assistent.md). Code: `KTH`.

## Wat het is

Kantoor-hulp is een verzameling hulpen rond het Kantoor van de eigenaar. Het offertedossier volgt per offerte in concept de aanvraag van de klant en de prijsaanvragen aan leveranciers: verzending, antwoord, opvolgen, bellen, de streefdatum en het vullen door de calculator; het staat als kaart bij een offerte in Sales. Offerte binnen en de prijsaanvraag laten de secretaris en de calculator in het Kantoor een leveranciersofferte omzetten in een conceptofferte en bij een offerteaanvraag van een klant prijsaanvragen als concept klaarzetten. Feedback laat het team meldingen doen en een wekelijkse check-in invullen; de eigenaar leest alles op `/portaal#feedback` en een geplande ronde van Claude oordeelt over meldingen.

## Afbakening en bestanden

Erbij: het offertedossier met de dossierronde en het handmatig koppelen; offerte binnen; de prijsaanvraag; de routes van feedback, de indeling, de belletjes, de check-in, de feedbackronde (`feedback-claude.mjs`) en het zelf uitrollen (`feedback-werk.mjs`).

Niet erbij (zie [koppelingen](koppelingen.md)): de motor, de routes en de lijst van leveranciers van het Kantoor (kantoor-motor); de schermen van feedback in het portaal (home); Kies je dashboard: de pagina `/kies` en sinds 21 december 2026 ook de routes in `kantoor/dashboardkeuze.mjs` met hun toets (home); de knop Feedback en de check-in in de schil (schil-en-home); de kaart van het dossier in Sales, Opvolgen en `POST /api/offerteconcept` (sales); de mailacties, de weging en de offertewijziging (mail-en-communicatie); de MCP-tools `feedback_geven` en `mijn_meldingen` (team-mcp); releases (samenwerking); het klantdossier uit notities (`notitie-dossier.mjs`, notities).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `kantoor/dossier.mjs` | Het offertedossier: werkdagen, de dossierronde, het opvolgconcept, de lijst en de routes | 254 |
| `kantoor/offerte-binnen.mjs` | Leveranciersofferte herkennen, de melding en de conceptofferte van de calculator; `BEDRAG` en `eigenDeel` | 169 |
| `kantoor/prijsaanvraag.mjs` | Offerteaanvraag van een klant herkennen, de melding en de prijsaanvragen per leverancier | 264 |
| `kantoor/feedback.mjs` | De routes van feedback en de check-in, de indeling en het belletje | 313 |
| `kantoor/feedback-claude.mjs` | De opdrachtregel van de feedbackronde, het oordeel, `belMelder`, `alleenOordeel`, `rondeStand` | 116 |
| `kantoor/feedback-werk.mjs` | Maak en uitrol van een fix uit feedback | 57 |
| `kantoor/toets-dossier.mjs` | Toets | 195 |
| `kantoor/toets-offerte.mjs` | Toets | 146 |
| `kantoor/toets-prijsaanvraag.mjs` | Toets (ook delen van de module mail) | 446 |
| `kantoor/toets-feedback.mjs` | Toets | 246 |
| `server.mjs` | Imports, de routes in de router, de sloten per host en rol, de taak `feedback-kijker`, de start van de motor met `push: null` | 2411 (deel) |
| `kantoor/motor.mjs` | De meldingen, de dagmelding en de opdrachten van de calculator die deze module aanroepen | (deel) |
| `migraties/507-kantoor-offerte.sql`, `migraties/510-offertedossier.sql`, `migraties/1062-feedback.sql`, `migraties/1088-feedback-claude.sql`, `migraties/1132-feedback-vraag.sql`, `migraties/1161-feedback-inbox.sql`, `migraties/1162-feedback-besluit.sql`, `migraties/1199-releases.sql` (deel), `migraties/1223-checkin.sql` (deel) | Tabellen, kolommen, flags en beleid | |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:22-26`, `server.mjs:123` (imports), `server.mjs:644`, `server.mjs:926`, `server.mjs:1021` (routes in de router), `server.mjs:239`, `server.mjs:267`, `server.mjs:293-294`, `server.mjs:308`, `server.mjs:328`, `server.mjs:349` (sloten), `server.mjs:1809-1816` (de calculator slaat op; motor zonder push), `server.mjs:2225-2231` (`feedback-kijker`); `kantoor/motor.mjs:567-577`, `kantoor/motor.mjs:641-645`, `kantoor/motor.mjs:835-868`, `kantoor/motor.mjs:1120-1161`; `app.js:1433-1434`, `app.js:1519-1523`, `app.js:5093`; `dzt-schil.js:654-800`; `achtergrond.mjs:48`.

Gelezen, helemaal: de zes niet-toetsbestanden uit de tabel en, voor 21 december 2026, `kantoor/dashboardkeuze.mjs` (nu module home); `migraties/507-kantoor-offerte.sql`, `510-offertedossier.sql`, `1062-feedback.sql`, `1088-feedback-claude.sql`, `1132-feedback-vraag.sql`, `1161-feedback-inbox.sql`, `1162-feedback-besluit.sql`, `1223-checkin.sql`, `1326-dashboardkeuze.sql`, `511-bundels.sql`.

Gelezen, deels: de vier toetsbestanden uit de tabel en `kantoor/toets-dashboardkeuze.mjs` (koppen van de blokken); `server.mjs` (239, 255-358, 524, 640-646, 920-930, 1015-1025, 1218-1226, 1805-1830, 2222-2232 en zoekresultaten); `kantoor/motor.mjs` (444-456, 562-580, 630-650, 825-880, 1110-1210); `kantoor/routes.mjs` (35-36, 130-175); `sales/schermen.js` (725-732, 961, 2195-2238); `portaal/portaal.js` (266-267, 393-399, 1499-1510, 1580-1590, 1640-1666, 2780-2789); `dzt-schil.js` (650-660, 730-800); `kies/scherm.js` (1-20, 122, 136); `urenmcp/mcp.mjs` (505-530); `migraties/1199-releases.sql` (zoekresultaten); `CLAUDE.md` (85-96, 425-432, 770-780, 846-870, 2604-2625, 3528-3536, 3960-3998); `achtergrond.mjs` (38-48); `push.mjs` (16, 107); `fit/routes.mjs:17`; `learning/stof.mjs:334-340`.

Niet gelezen: `kantoor/leveranciers.mjs` (module kantoor-motor; namen van leveranciers), de rest van `kantoor/motor.mjs`, `kantoor/kern.mjs` en `kantoor/bronnen.mjs` (kantoor-motor), `mail/acties.mjs` buiten de aanroep (mail), `sales.mjs` (sales), `docs/` (alleen gezocht; geen sectie gevonden die meer zegt dan `CLAUDE.md`).

## Wie mag wat

Welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `offerte.lezen` en `tarief.lezen` | Het dossier bij een offerte lezen. `tarief.*` houdt alleen het account van de eigenaar | `kantoor/dossier.mjs:217`, `server.mjs:322`, `server.mjs:524` |
| `offerte.schrijven` (en editor van het postvak) | Een klantaanvraag of verstuurde prijsaanvraag met de hand koppelen | `kantoor/dossier.mjs:222`, `kantoor/dossier.mjs:211-213` |
| `offerte.lezen` | De dossiers met de volgende stap in Opvolgen (module sales) | `opvolgen/routes.mjs:62` |
| De eigenaar (`cc.eigenaar` en het e-mailadres van de eigenaar) | Ja of Nee op offerte binnen en offerteaanvraag in het Kantoor; alle feedback lezen; de stand en het besluit zetten; het screenshot van iedereen | `kantoor/routes.mjs:130-170`, `fit/routes.mjs:17`, `kantoor/feedback.mjs:163`, `kantoor/feedback.mjs:261`, `kantoor/feedback.mjs:306` |
| Iedereen behalve de agent | Een melding doen, de eigen meldingen en check-in lezen, een check-in invullen, op een vraag antwoorden, het eigen screenshot openen | `kantoor/feedback.mjs:93` |
| Teamlid (niet finance, partner, marketing, klant, agent of de eigenaar) | De check-in wordt aangeboden | `kantoor/feedback.mjs:48`, `kantoor/feedback.mjs:182` |
| Host `portal.dztechnologies.dev` | `feedback`, `feedbackbeeld`, `feedbackantwoord` voor iedereen; `feedbackstand` en het dossier alleen voor de eigenaar | `server.mjs:267-268`, `server.mjs:293-294`, `server.mjs:308` |
| Host `uren.dztechnologies.dev` | Alleen `/api/feedback` van deze module | `server.mjs:239` |
| Rol stagiair op `app.` | `GET`/`POST /api/feedback`, `GET /api/feedbackbeeld` | `server.mjs:328` |
| Rol marketing | `GET`/`POST /api/feedback` | `server.mjs:349` |
| Rijbeveiliging | `feedback`: eigen rijen; de eigenaar leest alles | `migraties/1062-feedback.sql:36-41` |
| Lokaal met de databaserol `eigenaar` | De feedbackronde en het uitrollen | `kantoor/feedback-claude.mjs:90`, `kantoor/feedback-werk.mjs:22` |

## Functionaliteiten

Groepen in `functionaliteiten/`: `offertedossier/` (KTH-01 tot en met KTH-12), `offerte-binnen/` (KTH-13 tot en met KTH-15), `prijsaanvraag/` (KTH-16 tot en met KTH-18), `feedback/` (KTH-19 tot en met KTH-29), `feedbackronde/` (KTH-30 tot en met KTH-34), `dashboardkeuze/` (KTH-35 en KTH-36, verplaatst naar home).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KTH-01 | Het offertedossier bij een offerte lezen | aan; in feite alleen de eigenaar (`tarief.lezen`) | [kth-01](functionaliteiten/offertedossier/kth-01-het-offertedossier-bij-een-offerte-lezen.md) |
| KTH-02 | Een oude klantaanvraag met de hand koppelen | aan | [kth-02](functionaliteiten/offertedossier/kth-02-een-oude-klantaanvraag-koppelen.md) |
| KTH-03 | Een verstuurde prijsaanvraag met de hand koppelen | aan | [kth-03](functionaliteiten/offertedossier/kth-03-een-verstuurde-prijsaanvraag-koppelen.md) |
| KTH-04 | Verzending van een prijsaanvraag herkennen | aan met de motor (`kantoor.motor`) | [kth-04](functionaliteiten/offertedossier/kth-04-verzending-van-een-prijsaanvraag-herkennen.md) |
| KTH-05 | Antwoord van een leverancier herkennen: prijs of antwoord | aan met de motor | [kth-05](functionaliteiten/offertedossier/kth-05-antwoord-van-een-leverancier-herkennen.md) |
| KTH-06 | Opvolgvoorstel na twee werkdagen zonder antwoord | beleid `opvolgconcept` (schaduw); push gaat niet | [kth-06](functionaliteiten/offertedossier/kth-06-opvolgvoorstel-na-twee-werkdagen.md) |
| KTH-07 | Opvolgconcept na Ja in het Kantoor | afhandeling aan; bron van het voorstel onbekend | [kth-07](functionaliteiten/offertedossier/kth-07-opvolgconcept-na-ja-in-het-kantoor.md) |
| KTH-08 | Bellen na vier werkdagen zonder antwoord | aan met de motor; push gaat niet | [kth-08](functionaliteiten/offertedossier/kth-08-bellen-na-vier-werkdagen.md) |
| KTH-09 | Melding bij een voorbije streefdatum | aan met de motor; push gaat niet | [kth-09](functionaliteiten/offertedossier/kth-09-melding-bij-een-voorbije-streefdatum.md) |
| KTH-10 | De calculator vult het dossier | beleid `dossierofferte` (schaduw) | [kth-10](functionaliteiten/offertedossier/kth-10-de-calculator-vult-het-dossier.md) |
| KTH-11 | De lijst van open dossiers met de volgende stap | aan | [kth-11](functionaliteiten/offertedossier/kth-11-de-lijst-van-open-dossiers.md) |
| KTH-12 | De dagmelding van de secretaris over dossiers | aan met de motor | [kth-12](functionaliteiten/offertedossier/kth-12-de-dagmelding-over-dossiers.md) |
| KTH-13 | Een leveranciersofferte herkennen | achter de flag `kantoor.offerte` (false) | [kth-13](functionaliteiten/offerte-binnen/kth-13-een-leveranciersofferte-herkennen.md) |
| KTH-14 | Melding "offerte binnen" van de secretaris | achter de flag `kantoor.offerte` (false); push gaat niet | [kth-14](functionaliteiten/offerte-binnen/kth-14-melding-offerte-binnen.md) |
| KTH-15 | Conceptofferte door de calculator | aan na Ja of vanuit KTH-10 | [kth-15](functionaliteiten/offerte-binnen/kth-15-conceptofferte-door-de-calculator.md) |
| KTH-16 | Een offerteaanvraag van een klant herkennen | aan; gevolg achter het beleid van de mailacties (schaduw) | [kth-16](functionaliteiten/prijsaanvraag/kth-16-een-offerteaanvraag-van-een-klant-herkennen.md) |
| KTH-17 | Melding offerteaanvraag met knop en voorgekozen klant | beleid `prijsaanvraag` (schaduw) | [kth-17](functionaliteiten/prijsaanvraag/kth-17-melding-offerteaanvraag-met-knop.md) |
| KTH-18 | Prijsaanvragen per leverancier als concept | aan na Ja; beleid `prijsaanvraag` moet `aan` zijn | [kth-18](functionaliteiten/prijsaanvraag/kth-18-prijsaanvragen-per-leverancier-als-concept.md) |
| KTH-19 | Een melding doen | aan | [kth-19](functionaliteiten/feedback/kth-19-een-melding-doen.md) |
| KTH-20 | De knop Feedback geven van de Uren-app | aan | [kth-20](functionaliteiten/feedback/kth-20-de-knop-feedback-van-de-uren-app.md) |
| KTH-21 | Indeling van een melding door het model | aan | [kth-21](functionaliteiten/feedback/kth-21-indeling-van-een-melding-door-het-model.md) |
| KTH-22 | Het belletje voor de eigenaar | aan | [kth-22](functionaliteiten/feedback/kth-22-het-belletje-voor-de-eigenaar.md) |
| KTH-23 | Eigen meldingen en check-in lezen | aan | [kth-23](functionaliteiten/feedback/kth-23-eigen-meldingen-en-check-in-lezen.md) |
| KTH-24 | De check-in van de week | aan | [kth-24](functionaliteiten/feedback/kth-24-de-check-in-van-de-week.md) |
| KTH-25 | Het overzicht voor de eigenaar: meldingen, rapport en check-in | aan | [kth-25](functionaliteiten/feedback/kth-25-het-overzicht-voor-de-eigenaar.md) |
| KTH-26 | De stand en het besluit van een melding zetten | aan | [kth-26](functionaliteiten/feedback/kth-26-stand-en-besluit-zetten.md) |
| KTH-27 | Antwoorden op een vraag van de feedbackronde | aan | [kth-27](functionaliteiten/feedback/kth-27-antwoorden-op-een-vraag-van-de-ronde.md) |
| KTH-28 | Het screenshot van een melding openen | aan; geen scherm stuurt een screenshot | [kth-28](functionaliteiten/feedback/kth-28-het-screenshot-openen.md) |
| KTH-29 | De voortgang van een melding | aan | [kth-29](functionaliteiten/feedback/kth-29-de-voortgang-van-een-melding.md) |
| KTH-30 | De feedbackronde leest open meldingen en wat uitgevoerd moet worden | aan als script; geplande taak buiten de repo | [kth-30](functionaliteiten/feedbackronde/kth-30-open-meldingen-en-uitvoeren-lezen.md) |
| KTH-31 | Een oordeel van de feedbackronde vastleggen | aan als script | [kth-31](functionaliteiten/feedbackronde/kth-31-een-oordeel-vastleggen.md) |
| KTH-32 | Alleen een oordeel voor meldingen buiten de coderollen | aan | [kth-32](functionaliteiten/feedbackronde/kth-32-alleen-een-oordeel-buiten-de-coderollen.md) |
| KTH-33 | Zelf oplossen en uitrollen: maak en uitrol | aan als script, alleen Windows | [kth-33](functionaliteiten/feedbackronde/kth-33-zelf-oplossen-en-uitrollen.md) |
| KTH-34 | De feedbackronde zichtbaar in Achtergrond | aan | [kth-34](functionaliteiten/feedbackronde/kth-34-de-ronde-zichtbaar-in-achtergrond.md) |
| KTH-35 | Een dashboard kiezen (Kies je dashboard) | verplaatst naar HOM-70 | [kth-35](functionaliteiten/dashboardkeuze/kth-35-een-dashboard-kiezen.md) |
| KTH-36 | De telling van de dashboardkeuze voor de eigenaar | verplaatst naar HOM-71 | [kth-36](functionaliteiten/dashboardkeuze/kth-36-de-telling-voor-de-eigenaar.md) |

Routes van de bronbestanden en waar ze staan:

| Route | Functionaliteit |
|---|---|
| `GET /api/offertes/:id/dossier` (`kantoor/dossier.mjs:215`) | KTH-01 |
| `POST /api/offertes/:id/dossier` (`kantoor/dossier.mjs:221`) | KTH-02, KTH-03 |
| `GET /api/feedback` (`kantoor/feedback.mjs:159`) | KTH-23, KTH-25, KTH-29 |
| `POST /api/feedback` (`kantoor/feedback.mjs:194`) | KTH-19, KTH-20, KTH-24 |
| `POST /api/feedbackstand` (`kantoor/feedback.mjs:259`) | KTH-26 |
| `POST /api/feedbackantwoord` (`kantoor/feedback.mjs:291`) | KTH-27 |
| `GET /api/feedbackbeeld` (`kantoor/feedback.mjs:302`) | KTH-28 |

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

Besluit Losseny, 21 december 2026 (*"alles klopt"* op het advies van Claude): `kantoor/dashboardkeuze.mjs` en `kantoor/toets-dashboardkeuze.mjs` gaan van deze module naar de module home, waar het scherm `/kies` al stond. De toewijzing in `scripts/indeling.py` is aangepast. De routes van Kies je dashboard staan nu beschreven in [HOM-70](../../schil-en-home/home/functionaliteiten/kies/hom-70-de-keuze-opslaan-of-intrekken.md) en [HOM-71](../../schil-en-home/home/functionaliteiten/kies/hom-71-de-telling-voor-de-eigenaar.md). KTH-35 en KTH-36 zijn verplaatst: hun oude beschrijving is weggehaald en er staat alleen een verwijzing (besluit Losseny, 21 december 2026). De rijen over de dashboardkeuze in de andere bestanden van deze module zijn weggehaald of verwijzen naar home.
