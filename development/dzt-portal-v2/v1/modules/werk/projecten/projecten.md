# Module: Projecten

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Projecten laat het team lopende klantprojecten volgen en uitvoeren: een bord met een kaart per project in vijf kolommen naar de huidige fase en per project een pagina met fases, projecttaken (de `projectstap`), opmerkingen, escaleren, voorstellen van de AI, het projectlog, notities die het model verwerkt, meetings en Bespreken met de klant. Een regel zet uit de agenda van de eigenaar de uitvoerdatum en de uitvoerder en geeft elk project een kleur en één zin (de standregel). Projecttaken kunnen met Notion worden uitgewisseld. Het teamoverleg (Vraag update en de geplande overdracht van al het open werk van een collega, `werk/overleg.mjs`) hoort sinds het besluit van Losseny van 21 december 2026 bij Service. Het scherm staat in Werk (`werk/scherm.js`, `#projecten`, `#project/<id>`, `#bespreken/<id>`), op de hosts `projecten.dztechnologies.dev` (startscherm Projecten), `service.dztechnologies.dev` en het portaal (`server.mjs:245-250`, `werk/scherm.js:273`, `werk/scherm.js:4994`).

## Afbakening en bestanden

Erbij: het bord, de projectpagina, projectgegevens, afronden, samenvoegen en de regel tegen dubbele projecten (`werk/dubbel.mjs`), partners en de rol partner (`werk/partner.mjs`), gedeelde PDF's en hun zicht; fases, projectsoort, akkoord, templates; projecttaken met opmerkingen, foto's, escaleren, wacht op, handleidingen, uren op een taak; Vul aan met AI; de uitwisseling met Notion en de import uit Linear; Bespreken met de klant; de uitvoering uit de agenda en de standregel; het projectlog; projectnotities en meetings met het verslag; de leesfuncties voor de klantkaart en het overzicht; de toetsen `werk/toets-partner.mjs` en `werk/toets-klantoverzicht.mjs`. `werk/dubbel.mjs`, `werk/partner.mjs` en de twee toetsen horen sinds 21 december 2026 bij deze module.

Niet erbij (zie [koppelingen](koppelingen.md)): tickets, Mijn werk, Wie doet wat en de kern van `werk/` (Service); Vraag update en de overdracht van werk (`werk/overleg.mjs`, sinds 21 december 2026 bij Service, SVC-61 tot en met SVC-64); de schil, router en offline van Werk (Werk-scherm); de documentatie per project, tekeningen en kabels, ook de rekenkern `werk/engineering.mjs` (Project-documenten, sinds 21 december 2026); voortgang, scope, oplevering, pakbonnen en licenties (Project-uitvoering); de mailronde en de mailregel in het projectlog (Mail naar werk); het akkoord-scherm (Sales); de klantkaart en klantdocumenten (Klanten); Mijn DZT (Klantportaal); de notitiemodule; de teamkoppeling (`urenmcp/`).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `werk/projecten.mjs` | Routes van bord, projectpagina, fases, soort, templates, taken, opmerkingen, escaleren, Vul aan met AI, voorstellen, partner, gedeelde PDF, samenvoegen; `bijAkkoord`, `projectStanden`, `voorOverzicht` | 1118 |
| `werk/projecttaken.mjs` | `volgendNr`, `weg`, `wegMetFase`; de import uit Linear; de uitwisseling met Notion | 341 |
| `werk/projectauto.mjs` | De regel uit de agenda, de standregel en de vorm, Projecten die aandacht vragen, Ongedaan/kies/Nee; opdrachtregel en zelftoets | 597 |
| `werk/projectlog.mjs` | Routes van het projectlog | 83 |
| `werk/projectnotitie.mjs` | Projectnotities met de ronde, prompt en keuring; meetings; het verslag als PDF | 244 |
| `werk/meetingrapport.mjs` | HTML van het meetingverslag; zelfcontrole | 96 |
| `werk/dubbel.mjs` | De regel tegen een tweede lopend project met dezelfde naam bij dezelfde klant en het samenvoegen van projecten (`voegSamen`; PRJ-05, PRJ-09) | 116 |
| `werk/partner.mjs` | De rol partner: welke projecten een partner ziet (`isPartnerRol`, `partnerProjecten`, `isPartnerVan`; PRJ-10) | 18 |
| `werk/toets-nieuwproject.mjs` | Toets nieuw project en samenvoegen | 121 |
| `werk/toets-projectauto.mjs` | Toets van de uitvoering uit de agenda | 130 |
| `werk/toets-partner.mjs` | Toets van de rol partner bij projecten (onder meer PRJ-10, PRJ-21, PRJ-22, PRJ-36) | 217 |
| `werk/toets-klantoverzicht.mjs` | Toets van de tekst voor de klant uit de projectpagina (PRJ-37) | 30 |
| `werk/scherm.js` | Het bord, de projectpagina, het taakvenster, Bespreken met klant, Meetings, Notitie, Logboek | 5067 (deel) |
| `server.mjs` | Het aanbieden van de routes, `bijAkkoord` naar Sales, drie achtergrondtaken, de hosts, `PARTNER_ROUTES` en `STAGIAIR_ROUTES` | 2411 (deel) |
| `migraties/1020-werk.sql` | `project`-kolommen, `projectfase`, vlag `werk` | 147 (deel) |
| `migraties/1046-projectsoort.sql`, `1054`, `1055`, `1057`, `1146`, `1147`, `1151`, `1164`, `1165`, `1175`, `1180`, `1262`, `1281` | `projectstap` en zijn kolommen, relaties, opmerkingen, soort, Notion | 33, 15, 49, 22, 5, 3, 72, 40, 11, 12, 3, 5, 8 |
| `migraties/1047-projectvoorstel.sql` | `projectvoorstel` | 29 |
| `migraties/1139-partner.sql` | `project_partner`, rol partner | 20 |
| `migraties/1148-projectnotitie.sql`, `1149`, `1150` | `projectnotitie`, meetings | 23, 6, 6 |
| `migraties/1192-projectlog.sql`, `1241` | `project_log`, `on_hold_reden`, `in_rapport` | 32, 11 |
| `migraties/1231-project-uitvoerder.sql` | `project.uitvoerder_id` | 3 |
| `migraties/1331-project-auto.sql` | `project.uitvoerdatum`, `project_auto`, instelling `project_auto` | 75 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:98-107`, `server.mjs:171` (imports); `server.mjs:923` (`bijAkkoord`); `server.mjs:928`, `server.mjs:1050-1051`, `server.mjs:1060-1062` (routes); taken `server.mjs:2065-2081`, `server.mjs:2297-2304`, `server.mjs:2363-2370`; `WERK_PAD` `server.mjs:250`; `STAGIAIR_ROUTES` `server.mjs:335-337`; `PARTNER_ROUTES` `server.mjs:341-344`; scherm `werk/scherm.js:200-214`, `werk/scherm.js:1701-2335`, `werk/scherm.js:3417-3652`, `werk/scherm.js:3963-4439`, router `werk/scherm.js:4991-5006`. Sinds 21 december 2026 horen bij Service: de import `server.mjs:133`, de route-aanroep `werk/routes.mjs:248`, de taak `werk-overdracht` (`server.mjs:2155-2159`) en het scherm `#overdracht` (`overdrachtScherm`, `werk/scherm.js:3417`; SVC-63).

Gelezen, helemaal: `werk/projecten.mjs`, `werk/projecttaken.mjs`, `werk/projectauto.mjs`, `werk/projectlog.mjs`, `werk/projectnotitie.mjs`, `werk/overleg.mjs`, `werk/meetingrapport.mjs`, `werk/engineering.mjs`. Bij het schrijven hoorden `werk/overleg.mjs` en `werk/engineering.mjs` bij deze module; sinds 21 december 2026 horen ze bij Service en Project-documenten.

Gelezen, deels: `werk/scherm.js` (200-214, 1877-2340, 3310-3330, 3417-3660, 3963-4440, 4985-5006 en de regels met de routes van deze module); `server.mjs` (243-250, 327-344, 1045-1064, 1121-1123, 2060-2085, 2140-2162, 2259-2264, 2290-2306, 2358-2376); `werk/routes.mjs` (110-128, 235-250); `werk/kern.mjs` (140-213, 455-461); `werk/dubbel.mjs` (1-73); `werk/aanvulling.mjs` (1-30); `werk/offline.js` (20-45); `urenmcp/mcp.mjs` (de aanroepen van deze routes en de registratie van de tools); de toetsbestanden op hun koppen; de migraties hierboven op hun regels over deze tabellen; `CLAUDE.md` (2404-2449, 2782-2822, 3062-3074, 3088-3096); [inventaris](../../../inventaris/inventaris.md) voor routes, tabellen, taken, vlaggen en MCP-tools.

Niet gelezen: zie [open vragen](open-vragen.md) (onder Niet onderzocht).

## Wie mag wat

De rij rol per recht komt uit de migraties; welke rechten een rol in productie heeft, is `[onbekend]` (zie [inventaris/rechten.md](../../../inventaris/rechten.md)).

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `werk.gebruiken` (het team), met de vlag `werk` | Het bord, de projectpagina, projectgegevens, afronden, fases, soort, templates, taken (alle velden), opmerkingen, escaleren, Vul aan met AI, voorstellen, het projectlog, notities, Ongedaan/kies/Nee uit de agenda | `werk/projecten.mjs:175`, `werk/projecten.mjs:856`, `werk/projectlog.mjs:21`, `werk/projectnotitie.mjs:124-125`, `werk/projectauto.mjs:363` |
| `werk.gebruiken` en `notitie.schrijven` | Meetings en het meetingverslag | `werk/projectnotitie.mjs:165`, `werk/projectnotitie.mjs:175`, `werk/projectnotitie.mjs:186`, `werk/projectnotitie.mjs:201` |
| `werk.beheren` | Partners koppelen | `werk/projecten.mjs:456` |
| `beheer.stamdata` | Een nieuw project maken (ook een nieuwe klant) | `werk/projecten.mjs:473`, `werk/projecten.mjs:284` |
| `offerte.lezen` en `factuur.lezen` | Geld op de projectpagina; op het portaal alleen de eigenaar | `werk/projecten.mjs:368` |
| De eigenaar (`cc.eigenaar` en zijn e-mailadres) | Een fase of taak weghalen; samenvoegen; mail bij het project; logregels van de mailregel zien en ongedaan maken; wacht op taken zetten; alle Projecten die aandacht vragen | `werk/projecten.mjs:183`, `werk/projecten.mjs:636`, `werk/projecten.mjs:936`, `werk/projecten.mjs:573`, `werk/projecten.mjs:407`, `werk/projectlog.mjs:19`, `werk/projectlog.mjs:67`, `werk/projecten.mjs:908`, `werk/projectauto.mjs:368` |
| De projectleider van het project | Wacht op taken zetten; een PDF delen, het zicht van een rapport zetten, zijn eigen upload weghalen | `werk/projecten.mjs:908`, `werk/projecten.mjs:233`, `werk/projecten.mjs:562` |
| Leider kunnen zijn | Alleen het account van de eigenaar en de adressen in `COLLEGAS` (namen niet overgenomen) | `werk/projecten.mjs:42-44` |
| `werk.eigen` (de stagiair) | Alleen de status van een projecttaak op zijn naam; opmerkingen en foto's bij die taak; de taak op sleutel | `werk/projecten.mjs:836`, `werk/projecten.mjs:238-240`, `server.mjs:335-337` |
| De rol partner | Alleen gekoppelde projecten: bord en pagina zonder uren en geld, + Taak zonder extern id, status, wacht-tekst, omschrijving en bespreken op een taak, opmerkingen, projectnotities, Bespreken met klant | `werk/projecten.mjs:177-181`, `werk/projecten.mjs:807-811`, `werk/projecten.mjs:848-855`, `werk/projectnotitie.mjs:124`, `server.mjs:341-344` |
| Het agent-account (`ik.agent`) | Niets in deze module | `werk/projecten.mjs:175`, `werk/projectlog.mjs:21`, `werk/projectnotitie.mjs:124`, `werk/projectauto.mjs:363` |
| Stagiair, partner, marketing | Geen Projecten die aandacht vragen en geen Ongedaan/kies/Nee uit de agenda | `werk/projectauto.mjs:361-363` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`, gegroepeerd per onderdeel. Routes van deze module: 56 bij het schrijven, allemaal bij een functionaliteit. De 8 routes van `werk/overleg.mjs` (`werk/overleg.mjs:158-260`) horen sinds 21 december 2026 bij Service; PRJ-51 tot en met PRJ-54 zijn daarom alleen nog een verwijzing. PRJ-56 is een verwijzing naar Project-documenten, omdat `werk/engineering.mjs` sinds 21 december 2026 daar hoort.

### Het bord (`functionaliteiten/bord/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PRJ-01 | Het projectenbord lezen | flag `werk` (false) | [prj-01-het-projectenbord-lezen.md](functionaliteiten/bord/prj-01-het-projectenbord-lezen.md) |
| PRJ-02 | Taken op deadline (Nu bezig) | flag `werk` (false) | [prj-02-taken-op-deadline.md](functionaliteiten/bord/prj-02-taken-op-deadline.md) |
| PRJ-03 | Een projectkaart naar een andere kolom slepen | flag `werk` (false) | [prj-03-een-projectkaart-naar-een-andere-kolom-slepen.md](functionaliteiten/bord/prj-03-een-projectkaart-naar-een-andere-kolom-slepen.md) |
| PRJ-04 | Slepen ongedaan maken | flag `werk` (false) | [prj-04-slepen-ongedaan-maken.md](functionaliteiten/bord/prj-04-slepen-ongedaan-maken.md) |
| PRJ-05 | Een project op het bord zetten of nieuw maken | flag `werk` (false) | [prj-05-een-project-op-het-bord-zetten-of-nieuw-maken.md](functionaliteiten/bord/prj-05-een-project-op-het-bord-zetten-of-nieuw-maken.md) |

### De projectpagina en het project (`functionaliteiten/project/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PRJ-06 | De projectpagina lezen | flag `werk` (false) | [prj-06-de-projectpagina-lezen.md](functionaliteiten/project/prj-06-de-projectpagina-lezen.md) |
| PRJ-07 | Projectgegevens wijzigen (leider, uitvoerder, data, on hold, alias, Drive-map) | flag `werk` (false) | [prj-07-projectgegevens-wijzigen.md](functionaliteiten/project/prj-07-projectgegevens-wijzigen.md) |
| PRJ-08 | Een project afronden of heropenen | flag `werk` (false) | [prj-08-een-project-afronden-of-heropenen.md](functionaliteiten/project/prj-08-een-project-afronden-of-heropenen.md) |
| PRJ-09 | Projecten samenvoegen | flag `werk` (false) | [prj-09-projecten-samenvoegen.md](functionaliteiten/project/prj-09-projecten-samenvoegen.md) |
| PRJ-10 | Een partner koppelen of loskoppelen | flag `werk` (false) | [prj-10-een-partner-koppelen-of-loskoppelen.md](functionaliteiten/project/prj-10-een-partner-koppelen-of-loskoppelen.md) |
| PRJ-11 | Een PDF delen met de klant (Mijn DZT) | flag `werk` (false) | [prj-11-een-pdf-delen-met-de-klant.md](functionaliteiten/project/prj-11-een-pdf-delen-met-de-klant.md) |
| PRJ-12 | Het zicht van een rapport zetten en een gedeelde PDF weghalen | flag `werk` (false) | [prj-12-zicht-van-een-rapport-en-weghalen.md](functionaliteiten/project/prj-12-zicht-van-een-rapport-en-weghalen.md) |

### Fases, soort en templates (`functionaliteiten/fases-en-soort/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PRJ-13 | Een fase toevoegen of de standaardfases zetten | flag `werk` (false) | [prj-13-een-fase-toevoegen-of-standaardfases-zetten.md](functionaliteiten/fases-en-soort/prj-13-een-fase-toevoegen-of-standaardfases-zetten.md) |
| PRJ-14 | Een fase wijzigen | flag `werk` (false) | [prj-14-een-fase-wijzigen.md](functionaliteiten/fases-en-soort/prj-14-een-fase-wijzigen.md) |
| PRJ-15 | Een fase weghalen | flag `werk` (false) | [prj-15-een-fase-weghalen.md](functionaliteiten/fases-en-soort/prj-15-een-fase-weghalen.md) |
| PRJ-16 | Een fase af of terug zetten | flag `werk` (false) | [prj-16-een-fase-af-of-terug-zetten.md](functionaliteiten/fases-en-soort/prj-16-een-fase-af-of-terug-zetten.md) |
| PRJ-17 | De projectsoort kiezen of wijzigen | flag `werk` (false) | [prj-17-de-projectsoort-kiezen-of-wijzigen.md](functionaliteiten/fases-en-soort/prj-17-de-projectsoort-kiezen-of-wijzigen.md) |
| PRJ-18 | Fases en leider bij akkoord op een offerte | aan (geen vlag) | [prj-18-fases-en-leider-bij-akkoord-op-een-offerte.md](functionaliteiten/fases-en-soort/prj-18-fases-en-leider-bij-akkoord-op-een-offerte.md) |
| PRJ-19 | Een projecttemplate toepassen | flag `werk` (false) | [prj-19-een-projecttemplate-toepassen.md](functionaliteiten/fases-en-soort/prj-19-een-projecttemplate-toepassen.md) |
| PRJ-20 | Bewaar als template | flag `werk` (false) | [prj-20-bewaar-als-template.md](functionaliteiten/fases-en-soort/prj-20-bewaar-als-template.md) |

### Taken (`functionaliteiten/taken/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PRJ-21 | Een taak toevoegen (+ Taak) | flag `werk` (false) | [prj-21-een-taak-toevoegen.md](functionaliteiten/taken/prj-21-een-taak-toevoegen.md) |
| PRJ-22 | Een taak wijzigen | flag `werk` (false) | [prj-22-een-taak-wijzigen.md](functionaliteiten/taken/prj-22-een-taak-wijzigen.md) |
| PRJ-23 | Een stap afvinken via de afvinkroute | flag `werk` (false); geen scherm | [prj-23-een-stap-afvinken-via-de-afvinkroute.md](functionaliteiten/taken/prj-23-een-stap-afvinken-via-de-afvinkroute.md) |
| PRJ-24 | Wacht op taken en vanzelf verder | flag `werk` (false) | [prj-24-wacht-op-taken-en-vanzelf-verder.md](functionaliteiten/taken/prj-24-wacht-op-taken-en-vanzelf-verder.md) |
| PRJ-25 | Een taak weghalen | flag `werk` (false) | [prj-25-een-taak-weghalen.md](functionaliteiten/taken/prj-25-een-taak-weghalen.md) |
| PRJ-26 | Een taak openen op sleutel | flag `werk` (false) | [prj-26-een-taak-openen-op-sleutel.md](functionaliteiten/taken/prj-26-een-taak-openen-op-sleutel.md) |
| PRJ-27 | Opmerkingen en foto's bij een taak | flag `werk` (false) | [prj-27-opmerkingen-en-fotos-bij-een-taak.md](functionaliteiten/taken/prj-27-opmerkingen-en-fotos-bij-een-taak.md) |
| PRJ-28 | Een taak escaleren | flag `werk` (false) | [prj-28-een-taak-escaleren.md](functionaliteiten/taken/prj-28-een-taak-escaleren.md) |
| PRJ-29 | Handleidingen bij een taak | flags `learning` (false) en `learning.kennis` (true) | [prj-29-handleidingen-bij-een-taak.md](functionaliteiten/taken/prj-29-handleidingen-bij-een-taak.md) |
| PRJ-30 | Uren op een taak lezen | flag `werk` (false) | [prj-30-uren-op-een-taak.md](functionaliteiten/taken/prj-30-uren-op-een-taak.md) |
| PRJ-31 | Vul aan met AI | flag `werk` (false) | [prj-31-vul-aan-met-ai.md](functionaliteiten/taken/prj-31-vul-aan-met-ai.md) |
| PRJ-32 | Ja of Nee op een voorstel van de AI | flag `werk` (false) | [prj-32-ja-of-nee-op-een-voorstel-van-de-ai.md](functionaliteiten/taken/prj-32-ja-of-nee-op-een-voorstel-van-de-ai.md) |
| PRJ-33 | Projecttaken uitwisselen met Notion | flag `projecttaken.notion` (false) | [prj-33-projecttaken-uitwisselen-met-notion.md](functionaliteiten/taken/prj-33-projecttaken-uitwisselen-met-notion.md) |
| PRJ-34 | De import van projecttaken uit Linear | dicht zodra `werk.schrijver` aan staat (false) | [prj-34-de-import-uit-linear.md](functionaliteiten/taken/prj-34-de-import-uit-linear.md) |
| PRJ-35 | Filters op de projectpagina | aan; alleen scherm | [prj-35-filters-op-de-projectpagina.md](functionaliteiten/taken/prj-35-filters-op-de-projectpagina.md) |

### Bespreken met de klant (`functionaliteiten/bespreken/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PRJ-36 | Bespreken met de klant (presentatiemodus) | flag `werk` (false); alleen scherm | [prj-36-bespreken-met-de-klant.md](functionaliteiten/bespreken/prj-36-bespreken-met-de-klant.md) |
| PRJ-37 | Overzicht voor de klant kopiëren | aan; alleen scherm | [prj-37-overzicht-voor-de-klant-kopieren.md](functionaliteiten/bespreken/prj-37-overzicht-voor-de-klant-kopieren.md) |

### Uitvoering uit de agenda en de standregel (`functionaliteiten/uitvoering-uit-de-agenda/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PRJ-38 | De standregel per project (kleur, zin en vorm) | aan; alleen lezen | [prj-38-de-standregel-per-project.md](functionaliteiten/uitvoering-uit-de-agenda/prj-38-de-standregel-per-project.md) |
| PRJ-39 | Uitvoerdatum en uitvoerder uit de agenda | instelling `project_auto` (schaduw) | [prj-39-uitvoerdatum-en-uitvoerder-uit-de-agenda.md](functionaliteiten/uitvoering-uit-de-agenda/prj-39-uitvoerdatum-en-uitvoerder-uit-de-agenda.md) |
| PRJ-40 | Ongedaan, een kandidaat kiezen of Nee op wat uit de agenda komt | flag `werk` (false) | [prj-40-ongedaan-kiezen-of-nee-op-wat-uit-de-agenda-komt.md](functionaliteiten/uitvoering-uit-de-agenda/prj-40-ongedaan-kiezen-of-nee-op-wat-uit-de-agenda-komt.md) |
| PRJ-41 | Projecten die aandacht vragen | flag `werk` (false) | [prj-41-projecten-die-aandacht-vragen.md](functionaliteiten/uitvoering-uit-de-agenda/prj-41-projecten-die-aandacht-vragen.md) |
| PRJ-42 | De schakelaar en de droogloop op de opdrachtregel | aan; opdrachtregel | [prj-42-de-schakelaar-en-de-droogloop-op-de-opdrachtregel.md](functionaliteiten/uitvoering-uit-de-agenda/prj-42-de-schakelaar-en-de-droogloop-op-de-opdrachtregel.md) |

### Projectlog, notities en meetings (`functionaliteiten/log-notities-en-meetings/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PRJ-43 | Het projectlog lezen en een regel toevoegen | flag `werk` (false) | [prj-43-het-projectlog-lezen-en-een-regel-toevoegen.md](functionaliteiten/log-notities-en-meetings/prj-43-het-projectlog-lezen-en-een-regel-toevoegen.md) |
| PRJ-44 | Een logregel in of uit het opleverrapport | flag `werk` (false) | [prj-44-een-logregel-in-of-uit-het-opleverrapport.md](functionaliteiten/log-notities-en-meetings/prj-44-een-logregel-in-of-uit-het-opleverrapport.md) |
| PRJ-45 | Een logregel van de mailregel ongedaan maken | flag `werk` (false) | [prj-45-een-logregel-van-de-mailregel-ongedaan-maken.md](functionaliteiten/log-notities-en-meetings/prj-45-een-logregel-van-de-mailregel-ongedaan-maken.md) |
| PRJ-46 | Een projectnotitie schrijven en laten verwerken | flag `werk` (false) | [prj-46-een-projectnotitie-schrijven-en-laten-verwerken.md](functionaliteiten/log-notities-en-meetings/prj-46-een-projectnotitie-schrijven-en-laten-verwerken.md) |
| PRJ-47 | Voorstellen uit een notitie toepassen | flag `werk` (false) | [prj-47-voorstellen-uit-een-notitie-toepassen.md](functionaliteiten/log-notities-en-meetings/prj-47-voorstellen-uit-een-notitie-toepassen.md) |
| PRJ-48 | Een notitie bewerken of opnieuw laten verwerken | flag `werk` (false) | [prj-48-een-notitie-bewerken-of-opnieuw-laten-verwerken.md](functionaliteiten/log-notities-en-meetings/prj-48-een-notitie-bewerken-of-opnieuw-laten-verwerken.md) |
| PRJ-49 | Meetings bij een project | flag `werk` (false) | [prj-49-meetings-bij-een-project.md](functionaliteiten/log-notities-en-meetings/prj-49-meetings-bij-een-project.md) |
| PRJ-50 | Een meetingverslag als PDF | flag `werk` (false) | [prj-50-een-meetingverslag-als-pdf.md](functionaliteiten/log-notities-en-meetings/prj-50-een-meetingverslag-als-pdf.md) |

### Overleg: Vraag update en de overdracht (`functionaliteiten/overleg/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PRJ-51 | Een update vragen (Vraag update) | verplaatst naar SVC-61 | [prj-51-een-update-vragen.md](functionaliteiten/overleg/prj-51-een-update-vragen.md) |
| PRJ-52 | Een gevraagde update geven | verplaatst naar SVC-62 | [prj-52-een-gevraagde-update-geven.md](functionaliteiten/overleg/prj-52-een-gevraagde-update-geven.md) |
| PRJ-53 | Een overdracht van werk plannen en bijstellen | verplaatst naar SVC-63 | [prj-53-een-overdracht-van-werk-plannen-en-bijstellen.md](functionaliteiten/overleg/prj-53-een-overdracht-van-werk-plannen-en-bijstellen.md) |
| PRJ-54 | Een overdracht uitvoeren (de ronde) | verplaatst naar SVC-64 | [prj-54-een-overdracht-uitvoeren.md](functionaliteiten/overleg/prj-54-een-overdracht-uitvoeren.md) |

### Leesfuncties voor andere modules en de rekenkern (`functionaliteiten/lezers-en-rekenkern/`)

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PRJ-55 | De stand van projecten voor de klantkaart en het overzicht | aan; `voorOverzicht` achter `werk` | [prj-55-de-stand-van-projecten-voor-klantkaart-en-overzicht.md](functionaliteiten/lezers-en-rekenkern/prj-55-de-stand-van-projecten-voor-klantkaart-en-overzicht.md) |
| PRJ-56 | Engineering: kabellijst en tekeningen (rekenkern) | verplaatst naar PDO-33, PDO-34, PDO-37, PDO-38 en PDO-39 | [prj-56-engineering-kabellijst-en-tekeningen-rekenkern.md](functionaliteiten/lezers-en-rekenkern/prj-56-engineering-kabellijst-en-tekeningen-rekenkern.md) |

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

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De oude beschrijvingen in PRJ-51 tot en met PRJ-54 zijn weggehaald; ze staan nu in SVC-61 tot en met SVC-64 (besluit Losseny, 21 december 2026: *"alles klopt"*). De oude beschrijving in PRJ-56 is ook weggehaald; `werk/engineering.mjs` staat nu beschreven in PDO-33, PDO-34, PDO-37, PDO-38 en PDO-39 van project-documenten, die daarvoor zijn aangevuld (21 december 2026). Wat de onderwerpbestanden van deze module over `werk/overleg.mjs` en `werk/engineering.mjs` zeiden, is op 21 december 2026 verhuisd naar de onderwerpbestanden van service en project-documenten; hier staat op die plekken een verwijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Erbij gekomen:**

| Bestand | Kwam van | Genoemd in deze module | Genoemd in de oude module |
|---|---|---|---|
| `werk/dubbel.mjs` | `service` | 2 | 0 |
| `werk/partner.mjs` | `service` | 1 | 0 |
| `werk/toets-klantoverzicht.mjs` | `service` | 1 | 0 |
| `werk/toets-partner.mjs` | `service` | 11 | 0 |

**Weggegaan:**

| Bestand | Ging naar | Genoemd in deze module | Genoemd in de nieuwe module |
|---|---|---|---|
| `werk/engineering.mjs` | `project-documenten` | 1 | 5 |
| `werk/overleg.mjs` | `service` | 4 | 0 |
