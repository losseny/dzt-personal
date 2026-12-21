# Module: Project-documenten

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Project-documenten bewaart alles wat bij een project aan documentatie hoort. Er zijn vier delen: de Drive-documenten per project met status, versie en een eigen kopie (`documenten/`); de documentatiemap in Drive die uit een sjabloon wordt gemaakt (`docmap/`); de projectdocumentatie met apparaten, inloggen op afstand, plekken, tekeningen, engineering, foto's en het installatierapport (`werk/projectdoc*.mjs`); en Neryx, dat de documentatie leest en bijwerkt met wat het op het netwerk ziet (`neryx/`). De schermen staan in Werk: het vak Bestanden en Documenten op de projectpagina `#project/<id>` en de documentatie op `#doc/<project>` met de onderpagina's `/soort/<soort>`, `/groep/<naam>`, `/plekken`, `/live`, `/engineering` en `/<regel>` (`werk/scherm.js:5005`). Claude leest en schrijft via vijf MCP-tools.

## Afbakening en bestanden

Erbij: documenten per project en hun kopie; de documentatiemap met knop, ronde en schakelaar; de projectdocumentatie met alle routes in `werk/projectdoc.mjs`, ook die van engineering; het installatierapport (de inhoud, niet de route); de rekenregels van engineering in `werk/engineering.mjs`; de import van een sheet; Neryx; de schermen van de documentatie in `werk/scherm.js`.

Niet erbij (zie [koppelingen](koppelingen.md)): de route `GET /api/projectdocrapport/:id` en het opleverrapport (Project-uitvoering, `oplevering/oplevering.mjs`); de projectpagina (Projecten); de software per apparaat (`/api/projectdocsoftware/:id`, Beveiliging); wat Mijn DZT laat zien (Klantportaal); de monitoring en storingen (Service); de wachtrij en kopie op het toestel (`werk/offline.js`, het scherm van Werk); de Drive-koppeling en de sleutelscripts (Geheimen en koppelingen); de Team-MCP zelf.

| Bestand | Rol | Aantal regels |
|---|---|---|
| `documenten/routes.mjs` | Documenten per project: vier routes en de kopieerronde | 191 |
| `docmap/docmap.mjs` | De documentatiemap: Drive-client, kopie van het sjabloon, de ronde, de schakelaar, de knop | 154 |
| `docmap/cli.mjs` | `npm run docmap`: de schakelaar zetten | 13 |
| `neryx/doc.mjs` | Neryx: de sleutel per box, lezen, de waarneming | 129 |
| `werk/projectdoc.mjs` | De projectdocumentatie: 38 routes, de kluis, keuringen, `installatieVan`, de import-lezer | 846 |
| `werk/projectdoc-import.mjs` | `npm run projectdoc:import`: een sheet inlezen | 33 |
| `werk/projectdoc-rapport.mjs` | De documentlaag in DZT-stijl en het installatierapport | 147 |
| `werk/engineering.mjs` | Engineering: de lijsten uit het engineeringpakket inlezen, een kabel keuren, het volgende kabelnummer en de vrije poort uitrekenen, de kabellijst als xlsx en de tekeningen per rack als PDF (PDO-33, PDO-34, PDO-37 tot en met PDO-39) | 454 |
| `server.mjs` | Het koppelen van de routes, de twee Neryx-routes, de twee taken, `WERK_PAD`, `PARTNER_ROUTES`, verzoekgroottes | 2411 (deel) |
| `werk/scherm.js` | De schermen van de documentatie en de vakken op de projectpagina | 5067 (deel) |
| `werk/offline.js` | De documentatie op het toestel en de wachtrij | 448 (deel) |
| `urenmcp/mcp.mjs` | Vijf MCP-tools | 1555 (deel) |
| `scripts/neryx-box.mjs` | Boxen en schakelaars van Neryx | 45 |
| `migraties/1138-projectdoc.sql` | `projectdoc` | 34 |
| `migraties/1143-projectdoc-foto.sql` | `projectdoc_foto`, `projectdoc.instructie` | 23 |
| `migraties/1144-projectdoc-modelfoto.sql` | `projectdoc_modelfoto` | 15 |
| `migraties/1145-projectdoc-tekening.sql` | `projectdoc_tekening`, `projectdoc_pin` | 29 |
| `migraties/1191-documenten.sql` | `documenten`, `document_kopie`, `project.drive_map_id` | 50 |
| `migraties/1197-projectdoc-toegang.sql` | soort `toegang` | 6 |
| `migraties/1220-projectdoc-plekken.sql` | `projectdoc_vervanging`, `projectdoc.voor_klant` | 28 |
| `migraties/1226-projectdoc-engineering.sql` | `projectdoc_engineering` | 17 |
| `migraties/1228-projectdoc-kabel.sql` | kolommen van `projectdoc_kabel` (tabel uit 1189) | 59 |
| `migraties/1319-mijndzt-klopt.sql` | `projectdoc.bewaakt` | 7 |
| `migraties/1359-project-alias-doc-geinstalleerd.sql` | stand `geinstalleerd`, `documenten.herkomst` | 36 (deel) |
| `migraties/1400-project-docmap.sql` | `project_docmap` | 14 |
| `migraties/1420-projectdoc-punten.sql` | `projectdoc_punt`, `projectdoc_versie`, vlag `projectdoc.punten` | 46 |
| `migraties/1425-neryx-documentatie.sql` | `neryx_box`, `neryx_waarneming`, vlaggen `neryx.doc` en `neryx.doc.schrijven` | 43 |
| `migraties/1465-toegang-verbinding.sql` | `toegang_verbinding` | 21 |
| `werk/toets-projectdoc.mjs` | Moduletoets van de documentatie | 738 |
| `documenten/toets.mjs` | Moduletoets van de documenten | 116 |
| `docmap/toets.mjs` | Moduletoets van de documentatiemap | 146 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:104`, `server.mjs:142`, `server.mjs:172`, `server.mjs:212`, `server.mjs:215` (imports); `server.mjs:929`, `server.mjs:971`, `server.mjs:1066` (routes gekoppeld); `server.mjs:1101`, `server.mjs:1474-1481` (Neryx); `server.mjs:1944-1945`, `server.mjs:1993-2001` (taken); `server.mjs:250`, `server.mjs:341-344` (sloten); `server.mjs:1137`, `server.mjs:1621` (bon en verzoekgrootte). In `werk/scherm.js`: `131-140`, `2273-2285`, `2297-3203`, `4405-4410`, `5005`.

Gelezen, helemaal: `documenten/routes.mjs`, `docmap/docmap.mjs`, `docmap/cli.mjs`, `neryx/doc.mjs`, `werk/projectdoc.mjs`, `werk/projectdoc-import.mjs`, `werk/projectdoc-rapport.mjs`, `scripts/neryx-box.mjs`, de vijftien migraties hierboven (van 1359 alleen de regels over deze module).

Gelezen, deels: `server.mjs` (104, 142, 172, 212-215, 250, 276, 335-345, 929, 971, 1066, 1101, 1116, 1137, 1339, 1474-1481, 1621, 1944-1945, 1993-2001); `werk/scherm.js` (128-140, 267, 1440-1448, 2255-2704, 2793, 2836-3205, 4404-4412, 5003-5008); `werk/offline.js` (1-60, 280-300, 320-335); `urenmcp/mcp.mjs` (745-820, 1255-1300); `oplevering/oplevering.mjs` (30-31, 183, 316-331); `klantportaal/routes.mjs` (23-24, 395-402); `werk/projecten.mjs` (397-398, 410-418, 518); `werk/partner.mjs` (9-10); `migraties/1189-klantportaal.sql` (28-48); `CLAUDE.md` (18-28, 3075-3095, 3226-3240, 3775-3797); `docs/handboek/storingsdraaiboek.md` (180); van de toetsbestanden de kopregels van de blokken en de genoemde regels.

Gelezen, helemaal op 21 december 2026: `werk/engineering.mjs` (PDO-33, PDO-34 en PDO-37 tot en met PDO-39 zijn toen aangevuld).

Niet gelezen: `werk/meetingrapport.mjs`, `werk/projectnotitie.mjs`, `werk/storing.mjs`, `klantportaal/` buiten de genoemde regels, `mail/projectbijlage.mjs` buiten regel 63, `drive.mjs`, `sleutel-drive-lezen.mjs`, `sleutel-drive-docmap.mjs`, de plannen in `plannen/` (buiten de repo).

## Wie mag wat

De rij rol per recht staat in [inventaris/rechten.md](../../../inventaris/rechten.md): `werk.gebruiken` hebben admin, manager, medewerker en techlead, niet finance en stagiair. Welke rechten een rol in productie heeft: `[onbekend]`.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `werk.gebruiken` (het team) | Alles lezen en wijzigen in de documentatie, de documenten en de engineering; wachtwoord tonen; foto's, tekeningen, plekken, verbinden; gevonden op het netwerk en meldingen koppelen; de modelfoto zetten; de documentatiemap maken (niet als stagiair, partner of klant) | `werk/projectdoc.mjs:164-166`, `werk/projectdoc.mjs:155`, `documenten/routes.mjs:57`, `docmap/docmap.mjs:141` |
| Partner van het project (rol `partner`, in `project_partner`) | De documentatie lezen; regels toevoegen en wijzigen; vervangen; wachtwoord tonen; foto's toevoegen en openen; plekken toevoegen en wijzigen; tekeningen en stippen; de engineering, de kabellijst en de PDF's lezen. Niet: storingen, gevonden op het netwerk, meldingen koppelen, verbinden, Klant mag zien, de modelfoto zetten, kabels wijzigen, documenten, de documentatiemap | `werk/projectdoc.mjs:164-166`, `werk/partner.mjs:9-10`, `server.mjs:341-344`, `werk/toets-partner.mjs:14-19` |
| De eigenaar (`cc.eigenaar` en het e-mailadres `EIGENAAR`) | Als enige weghalen: regel, plek, foto, modelfoto, tekening, kabel; Klant mag zien; alle verbindingen lezen | `werk/projectdoc.mjs:162`, `werk/projectdoc.mjs:377`, `werk/projectdoc.mjs:426`, `server.mjs:316` |
| De projectleider (`project.leider_id`, met `werk.gebruiken`) | Klant mag zien op zijn project | `werk/projectdoc.mjs:376-377` |
| De rol `techlead` | Alle verbindingen van een project lezen | `werk/projectdoc.mjs:426` |
| De rol `stagiair` | Niets van deze module (geen `werk.gebruiken`); de knop voor de documentatiemap is verborgen | `werk/toets-projectdoc.mjs:78`, `werk/scherm.js:2282`, `docmap/docmap.mjs:141` |
| Het agent-account (`ik.agent`) | Niets van deze module | `werk/projectdoc.mjs:165`, `documenten/routes.mjs:57`, `docmap/docmap.mjs:141` |
| Een Neryx-box (sleutel in `x-dzt-neryx`) | De apparaten van zijn ene project lezen en een waarneming sturen | `neryx/doc.mjs:71-127`, `server.mjs:1474-1481` |
| De vlag `werk` uit | Alle routes van de documentatie en de documenten geven 404 | `werk/projectdoc.mjs:165`, `documenten/routes.mjs:57` |

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`, gegroepeerd per onderdeel: `documenten/` (01-06), `documentatiemap/` (07-09), `apparaten/` (10-23), `toegang/` (24-25), `plekken/` (26-29), `tekeningen/` (30-32), `engineering/` (33-39), `rapport-en-import/` (40-42), `neryx/` (43-46), `claude-en-offline/` (47-48).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| PDO-01 | De documenten van een project lezen | aan | [documenten/pdo-01-de-documenten-van-een-project-lezen.md](functionaliteiten/documenten/pdo-01-de-documenten-van-een-project-lezen.md) |
| PDO-02 | Een Drive-document koppelen | aan; geen scherm, via Claude | [documenten/pdo-02-een-drive-document-koppelen.md](functionaliteiten/documenten/pdo-02-een-drive-document-koppelen.md) |
| PDO-03 | Status, versie of titel van een document wijzigen | aan; geen scherm, via Claude | [documenten/pdo-03-status-versie-of-titel-van-een-document-wijzigen.md](functionaliteiten/documenten/pdo-03-status-versie-of-titel-van-een-document-wijzigen.md) |
| PDO-04 | De eigen kopie van een document openen | aan | [documenten/pdo-04-de-eigen-kopie-van-een-document-openen.md](functionaliteiten/documenten/pdo-04-de-eigen-kopie-van-een-document-openen.md) |
| PDO-05 | De kopieerronde uit Drive | aan; zonder Drive-toestemming leest hij niets | [documenten/pdo-05-de-kopieerronde-uit-drive.md](functionaliteiten/documenten/pdo-05-de-kopieerronde-uit-drive.md) |
| PDO-06 | Documenten via Claude | aan | [documenten/pdo-06-documenten-via-claude.md](functionaliteiten/documenten/pdo-06-documenten-via-claude.md) |
| PDO-07 | De documentatiemap maken met de knop | aan | [documentatiemap/pdo-07-de-documentatiemap-maken-met-de-knop.md](functionaliteiten/documentatiemap/pdo-07-de-documentatiemap-maken-met-de-knop.md) |
| PDO-08 | De documentatiemap vanzelf bij een nieuw project | instelling `project_docmap` (zonder rij uit; uit, schaduw of aan) | [documentatiemap/pdo-08-de-documentatiemap-vanzelf-bij-een-nieuw-project.md](functionaliteiten/documentatiemap/pdo-08-de-documentatiemap-vanzelf-bij-een-nieuw-project.md) |
| PDO-09 | De schakelaar van de documentatiemap zetten | aan (opdrachtregel) | [documentatiemap/pdo-09-de-schakelaar-van-de-documentatiemap-zetten.md](functionaliteiten/documentatiemap/pdo-09-de-schakelaar-van-de-documentatiemap-zetten.md) |
| PDO-10 | De documentatie van een project lezen | aan; scherm met tegels achter flag `projectdoc.punten` (false) | [apparaten/pdo-10-de-documentatie-van-een-project-lezen.md](functionaliteiten/apparaten/pdo-10-de-documentatie-van-een-project-lezen.md) |
| PDO-11 | Een regel toevoegen | aan | [apparaten/pdo-11-een-regel-toevoegen.md](functionaliteiten/apparaten/pdo-11-een-regel-toevoegen.md) |
| PDO-12 | Een regel wijzigen | aan | [apparaten/pdo-12-een-regel-wijzigen.md](functionaliteiten/apparaten/pdo-12-een-regel-wijzigen.md) |
| PDO-13 | Een regel weghalen | aan | [apparaten/pdo-13-een-regel-weghalen.md](functionaliteiten/apparaten/pdo-13-een-regel-weghalen.md) |
| PDO-14 | Een wachtwoord tonen | aan | [apparaten/pdo-14-een-wachtwoord-tonen.md](functionaliteiten/apparaten/pdo-14-een-wachtwoord-tonen.md) |
| PDO-15 | Klant mag zien | aan | [apparaten/pdo-15-klant-mag-zien.md](functionaliteiten/apparaten/pdo-15-klant-mag-zien.md) |
| PDO-16 | Een apparaat vervangen | aan | [apparaten/pdo-16-een-apparaat-vervangen.md](functionaliteiten/apparaten/pdo-16-een-apparaat-vervangen.md) |
| PDO-17 | De geschiedenis van een apparaat | route aan; scherm achter flag `projectdoc.punten` (false) | [apparaten/pdo-17-de-geschiedenis-van-een-apparaat.md](functionaliteiten/apparaten/pdo-17-de-geschiedenis-van-een-apparaat.md) |
| PDO-18 | Foto's bij een apparaat | aan | [apparaten/pdo-18-fotos-bij-een-apparaat.md](functionaliteiten/apparaten/pdo-18-fotos-bij-een-apparaat.md) |
| PDO-19 | De foto van een model | aan | [apparaten/pdo-19-de-foto-van-een-model.md](functionaliteiten/apparaten/pdo-19-de-foto-van-een-model.md) |
| PDO-20 | De storingsgeschiedenis van een apparaat | aan | [apparaten/pdo-20-de-storingsgeschiedenis-van-een-apparaat.md](functionaliteiten/apparaten/pdo-20-de-storingsgeschiedenis-van-een-apparaat.md) |
| PDO-21 | Het apparaatprofiel | aan (scherm) | [apparaten/pdo-21-het-apparaatprofiel.md](functionaliteiten/apparaten/pdo-21-het-apparaatprofiel.md) |
| PDO-22 | Meldingen zonder documentatie koppelen | aan; blok alleen op het scherm met tegels | [apparaten/pdo-22-meldingen-zonder-documentatie-koppelen.md](functionaliteiten/apparaten/pdo-22-meldingen-zonder-documentatie-koppelen.md) |
| PDO-23 | Eigen groepen van apparaten | scherm achter flag `projectdoc.punten` (false) | [apparaten/pdo-23-eigen-groepen-van-apparaten.md](functionaliteiten/apparaten/pdo-23-eigen-groepen-van-apparaten.md) |
| PDO-24 | Inloggen op afstand | aan | [toegang/pdo-24-inloggen-op-afstand.md](functionaliteiten/toegang/pdo-24-inloggen-op-afstand.md) |
| PDO-25 | Verbindingen vastleggen | aan; knop alleen bij RustDesk | [toegang/pdo-25-verbindingen-vastleggen.md](functionaliteiten/toegang/pdo-25-verbindingen-vastleggen.md) |
| PDO-26 | Plekken: lijst en samenvatting | flag `projectdoc.punten` (false) | [plekken/pdo-26-plekken-lijst-en-samenvatting.md](functionaliteiten/plekken/pdo-26-plekken-lijst-en-samenvatting.md) |
| PDO-27 | Een plek toevoegen of wijzigen | flag `projectdoc.punten` (false) | [plekken/pdo-27-een-plek-toevoegen-of-wijzigen.md](functionaliteiten/plekken/pdo-27-een-plek-toevoegen-of-wijzigen.md) |
| PDO-28 | Een plek weghalen | flag `projectdoc.punten` (false) | [plekken/pdo-28-een-plek-weghalen.md](functionaliteiten/plekken/pdo-28-een-plek-weghalen.md) |
| PDO-29 | De geschiedenis van een plek | flag `projectdoc.punten` (false) | [plekken/pdo-29-de-geschiedenis-van-een-plek.md](functionaliteiten/plekken/pdo-29-de-geschiedenis-van-een-plek.md) |
| PDO-30 | Tekeningen toevoegen, openen en weghalen | aan | [tekeningen/pdo-30-tekeningen-toevoegen-openen-en-weghalen.md](functionaliteiten/tekeningen/pdo-30-tekeningen-toevoegen-openen-en-weghalen.md) |
| PDO-31 | Apparaten op een tekening plaatsen | aan | [tekeningen/pdo-31-apparaten-op-een-tekening-plaatsen.md](functionaliteiten/tekeningen/pdo-31-apparaten-op-een-tekening-plaatsen.md) |
| PDO-32 | Live overzicht uit de monitoring | aan (scherm) | [tekeningen/pdo-32-live-overzicht-uit-de-monitoring.md](functionaliteiten/tekeningen/pdo-32-live-overzicht-uit-de-monitoring.md) |
| PDO-33 | De kabellijst en de samenvatting lezen | aan | [engineering/pdo-33-de-kabellijst-en-de-samenvatting-lezen.md](functionaliteiten/engineering/pdo-33-de-kabellijst-en-de-samenvatting-lezen.md) |
| PDO-34 | Een kabel toevoegen of wijzigen | aan | [engineering/pdo-34-een-kabel-toevoegen-of-wijzigen.md](functionaliteiten/engineering/pdo-34-een-kabel-toevoegen-of-wijzigen.md) |
| PDO-35 | Meerdere kabels tegelijk wijzigen | aan | [engineering/pdo-35-meerdere-kabels-tegelijk-wijzigen.md](functionaliteiten/engineering/pdo-35-meerdere-kabels-tegelijk-wijzigen.md) |
| PDO-36 | Een kabel weghalen | aan | [engineering/pdo-36-een-kabel-weghalen.md](functionaliteiten/engineering/pdo-36-een-kabel-weghalen.md) |
| PDO-37 | Lijsten inlezen | aan | [engineering/pdo-37-lijsten-inlezen.md](functionaliteiten/engineering/pdo-37-lijsten-inlezen.md) |
| PDO-38 | De kabellijst als xlsx | aan | [engineering/pdo-38-de-kabellijst-als-xlsx.md](functionaliteiten/engineering/pdo-38-de-kabellijst-als-xlsx.md) |
| PDO-39 | De engineeringtekeningen als PDF | aan | [engineering/pdo-39-de-engineeringtekeningen-als-pdf.md](functionaliteiten/engineering/pdo-39-de-engineeringtekeningen-als-pdf.md) |
| PDO-40 | Het installatierapport en de sectie-PDF | aan; route in Project-uitvoering; plekken achter flag | [rapport-en-import/pdo-40-het-installatierapport-en-de-sectie-pdf.md](functionaliteiten/rapport-en-import/pdo-40-het-installatierapport-en-de-sectie-pdf.md) |
| PDO-41 | De documentlaag in DZT-stijl | aan (functie) | [rapport-en-import/pdo-41-de-documentlaag-in-dzt-stijl.md](functionaliteiten/rapport-en-import/pdo-41-de-documentlaag-in-dzt-stijl.md) |
| PDO-42 | Een documentatiesheet importeren | aan (opdrachtregel) | [rapport-en-import/pdo-42-een-documentatiesheet-importeren.md](functionaliteiten/rapport-en-import/pdo-42-een-documentatiesheet-importeren.md) |
| PDO-43 | Neryx leest de documentatie | flag `neryx.doc` (false) | [neryx/pdo-43-neryx-leest-de-documentatie.md](functionaliteiten/neryx/pdo-43-neryx-leest-de-documentatie.md) |
| PDO-44 | Neryx meldt wat het op het netwerk ziet | flag `neryx.doc` (false); schaduw zolang `neryx.doc.schrijven` (false) | [neryx/pdo-44-neryx-meldt-wat-het-op-het-netwerk-ziet.md](functionaliteiten/neryx/pdo-44-neryx-meldt-wat-het-op-het-netwerk-ziet.md) |
| PDO-45 | Gevonden op het netwerk: toevoegen of negeren | lijst achter flag `neryx.doc` (false) | [neryx/pdo-45-gevonden-op-het-netwerk-toevoegen-of-negeren.md](functionaliteiten/neryx/pdo-45-gevonden-op-het-netwerk-toevoegen-of-negeren.md) |
| PDO-46 | Neryx-boxen en schakelaars beheren | aan (script op de server) | [neryx/pdo-46-neryx-boxen-en-schakelaars-beheren.md](functionaliteiten/neryx/pdo-46-neryx-boxen-en-schakelaars-beheren.md) |
| PDO-47 | Documentatie via Claude | aan; plekken achter flag | [claude-en-offline/pdo-47-documentatie-via-claude.md](functionaliteiten/claude-en-offline/pdo-47-documentatie-via-claude.md) |
| PDO-48 | De documentatie offline op het toestel | aan | [claude-en-offline/pdo-48-de-documentatie-offline-op-het-toestel.md](functionaliteiten/claude-en-offline/pdo-48-de-documentatie-offline-op-het-toestel.md) |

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
| `scripts/neryx-box.mjs` | `uitrol-en-bewaking` | 1 | 1 |
| `werk/engineering.mjs` | `projecten` | 5 | 1 |
