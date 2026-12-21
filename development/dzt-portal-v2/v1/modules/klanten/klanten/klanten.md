# Module: Klanten

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

De module Klanten laat zien wie een klant is en wat er met hem loopt. Er zijn twee klantkaarten: het profiel in Command (`#klant/<id>`, met rechten per onderdeel, offertes, facturen, deals, inkoop en de klantreis) en de klantkaart van het team in het portaal (`/werk#klanten` en `/werk#klant/<id>`, met een vaste veldenlijst zonder geld). De klantenlijst van Command stuurt door naar die van het portaal. Daarnaast: het klantprofiel en de contactpersonen (vroeger in Notion, nu in PostgreSQL achter flags), rapporten per klant met een zicht, een rapport als webpagina bewerken, de klantfeiten voor Claude, klanten aanmaken, wijzigen en samenvoegen. Voor de eigenaar staat Nieuwe klant? op `/portaal#feedback`.

## Afbakening en bestanden

Erbij: het overzicht en profiel in Command; de klantkaart, de lijst en de feiten voor het team; het lezen van klantgegevens uit Notion of PostgreSQL en de herkenning van mail en afspraken per klant; profiel, contactpersonen en technisch contact bewaren; een klant aanmaken, wijzigen en samenvoegen; rapporten (`klant_document`) met zicht en bewerken als webpagina; de inkoop en de klantreis op het profiel; Nieuwe klant?; de overstap van het CRM naar PostgreSQL.

Niet erbij (zie [koppelingen](koppelingen.md)): Mijn DZT en het klantportaal (Klantportaal), Care-contracten, de Care-reis en het Care-rapport (Care), het klantdossier en notities (Notities), projecten, projecttaken, `projectStanden` en samenvoegen in `werk/dubbel.mjs` (Projecten), de functies in `klanten/inkoop.mjs` die de inkoop per project lezen (sinds 21 december 2026 Orders en PO; het profiel roept ze aan, zie KLA-07), tickets en de escalatieklok (Service), kansen en offertes (Kansen, Offertes), facturen (Facturen), de koppeling met Notion in `koppeling.mjs` (Geheimen en koppelingen), de teamkoppeling (Uren-MCP) en de lokale koppeling (Assistent en gesprek).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `klanten/routes.mjs` | Overzicht, profiel, laatste contact, logo, profiel en contact bewaren, technisch contact, samenvoegen; de lezing van de klantgegevens; `importKoppeling` en `laatsteMail` | 448 |
| `klanten/team.mjs` | De klantkaart van het team: lijst, kaart, feiten, rapport openen, zicht, rapport bewerken als webpagina, logo | 302 |
| `klanten/kern.mjs` | Puur: Notion-pagina's naar objecten, wie is wie in mail en agenda, tier, koppelvoorstellen | 169 |
| `klanten/crm-db.mjs` | Klantgegevens lezen uit PostgreSQL; import uit het Notion-archief; verhuizen naar één klantrecord (scripts) | 151 |
| `klanten/crm-schrijf.mjs` | Profiel en contactpersonen keuren en bewaren | 144 |
| `klanten/documenten.mjs` | Rapporten: lezen, toevoegen, PDF, verwijderen; zicht | 93 |
| `klanten/reis.mjs` | De klantreis | 79 |
| `klanten/logo.mjs` | Het logo veilig ophalen | 104 |
| `klanten/feiten.mjs` | De tekst van de klantfeiten en `compact` | 48 |
| `klanten/nieuw.mjs` | Nieuwe klant?: signalen, Maak klant, Nee | 192 |
| `klanten/nieuw-schakelaar.mjs` | Script voor de flags van Nieuwe klant? | 18 |
| `klanten/toets.mjs` | Moduletoets | 553 |
| `klanten/toets-crm.mjs` | Toets van de klantgegevens in PostgreSQL | 141 |
| `klanten/toets-documenten.mjs` | Toets van rapporten en de klantreis | 131 |
| `klanten/toets-nieuw.mjs` | Toets van Nieuwe klant? | 103 |
| `server.mjs` | `POST /api/klanten`, `PUT /api/klanten/:id`, het inhaken van de routes, de sloten per host en rol | 2411 (deel) |
| `app.js` | Het overzicht, het profiel, het venster Rapport, Factuurgegevens, Samenvoegen en Klant toevoegen in Command | 10624 (deel) |
| `werk/scherm.js` | De klantenlijst en de klantkaart van het team, het zicht van een rapport | 5067 (deel) |
| `portaal/portaal.js` | Het blok Nieuwe klant? op `/portaal#feedback` | 2827 (deel) |
| `migraties/1021-klant-document.sql` | `klant_document` | 26 |
| `migraties/1216-crm.sql` | `crm_pagina`, flag `crm.postgres` | 27 |
| `migraties/1283-klantprofiel-en-contacten.sql` | `klant.profiel`, `klant_contact`, flag `crm.klanttabel` | 23 |
| `migraties/1275-reisbudget-verslag-web.sql` | `klant_document.row_version`, `klant_document_versie` | 28 |
| `migraties/1395-nieuwe-klant-signaal.sql` | `klant_signaal`, twee flags | 22 |
| `migraties/1430-klantstand-en-zicht.sql` | `klant_document.zicht` en de trigger | 19 |
| `migraties/027-klant-via.sql` | `klant.via_klant_id` | 5 |

Routes, taken en schermen van deze module in gedeelde bestanden: `server.mjs:102`, `server.mjs:108`, `server.mjs:114-115` (imports), `server.mjs:592-598` (`maakKlantRoutes` en de functies zonder route), `server.mjs:830-875` (`POST /api/klanten`, `PUT /api/klanten/:id`), `server.mjs:933` (Nieuwe klant?), `server.mjs:1068-1070` (inhaken), `server.mjs:1690`; sloten `server.mjs:250`, `server.mjs:278-279`, `server.mjs:288`, `server.mjs:307`, `server.mjs:334`, `server.mjs:1550`. Schermen: `app.js:537`, `app.js:2588-2620`, `app.js:2886-2894`, `app.js:2972-2986`, `app.js:8802-9158`; `werk/scherm.js:686-921`, `werk/scherm.js:3624-3631`; `portaal/portaal.js:267`, `portaal/portaal.js:1582`, `portaal/portaal.js:1696-1737`. Deze module heeft geen achtergrondtaak met `elke(...)`; de lezingen van klantgegevens, logo's en inkoop gebeuren op verzoek (KLA-10, KLA-04, KLA-07).

Gelezen, helemaal: alle niet-toetsbestanden in `klanten/`, de migraties 027, 1021, 1216, 1283, 1395 en 1430.

Gelezen, deels: `server.mjs` (250-345, 590-640, 830-875, 1134-1150, 1550, 1618-1645, 1690 en de regels die op klanten zoeken oplevert); `app.js` (112-142, 386-396, 528-540, 2540-2620, 2870-2896, 2968-2990, 8800-9170); `werk/scherm.js` (684-921, 3624-3650); `portaal/portaal.js` (1690-1737); `mcp-tools.mjs` (210-280); `mcp.mjs` (210-250); `urenmcp/mcp.mjs` (1390-1430, 425-470); `werk/dubbel.mjs` (70-102); `werk/kern.mjs` (17-32); `koppeling.mjs` (14, 43-44); de toetsbestanden (kopregels van de blokken); `CLAUDE.md` (1009-1036, 1985-2009, 2060-2078, 3356-3370, 3589-3605, 3974-3995); de migraties 001, 006, 1275, 1282 en de regels over `klant_document` in 1056, 1221, 1229, 1246, 1290, 1301 en 1316.

Niet gelezen: `werk/projecten.mjs`, `werk/escalatie.mjs`, `mail/koppelregel.mjs`, `klantportaal/`, `notities.mjs`, `factuur_pdf.mjs`, `beveiliging/` (buiten de afbakening, alleen als koppeling genoemd); `docs/` (geen document over klanten gevonden op naam); de plannen in `plannen/` (buiten de repo).

Niet van toepassing: `achtergrondtaken.md` (geen taak met `elke(...)` in deze module) en `offline-en-toestellen.md` (de module bewaart niets op het toestel; zie [flags en instellingen](flags-en-instellingen.md)).

## Wie mag wat

De rij rol per recht komt uit de migraties (`inventaris/rechten.md`). Welke rechten een rol in productie heeft, is `[onbekend]`.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| Elk account | Het overzicht en het profiel in Command, het laatste contact uit het profiel, het logo; rapporten lezen en openen behalve vertrouwelijke | `klanten/routes.mjs:240`, `klanten/routes.mjs:276`, `klanten/routes.mjs:417`, `klanten/documenten.mjs:48` |
| `offerte.lezen` (admin, finance, manager, techlead) | Offertes, het bedrag van een Notion-project en de inkoop op het profiel; samen met `deal.lezen` de klantreis | `klanten/routes.mjs:42`, `klanten/routes.mjs:292`, `klanten/routes.mjs:298`, `klanten/routes.mjs:304` |
| `deal.lezen` (admin, finance, manager, techlead) | Open deals en offertes uit op het profiel en in het overzicht | `klanten/routes.mjs:269`, `klanten/routes.mjs:371` |
| `deal.schrijven` (admin) | Vrije notities uit het profiel zien; profiel, contactpersonen en technisch contact bewaren | `klanten/routes.mjs:42`, `klanten/routes.mjs:393`, `klanten/routes.mjs:400`, `klanten/routes.mjs:407` |
| `factuur.lezen` (admin, finance; alleen het account van de eigenaar houdt het) | Facturen en het Care-bedrag op het profiel | `klanten/routes.mjs:294`, `klanten/routes.mjs:333`, `server.mjs:322`, `server.mjs:524` |
| `rapport.alle` (admin, finance, manager, techlead) | Uren per locatie en uren dit jaar | `klanten/routes.mjs:250`, `klanten/routes.mjs:315` |
| `mail.gebruiken` (met een grant op een mailbox) | Het laatste mailcontact en de recente gesprekken | `klanten/routes.mjs:125`, `klanten/routes.mjs:432` |
| `koppeling.beheer` (admin, techlead) | Koppelvoorstellen naar een Notion-klant en een Notion-project | `klanten/routes.mjs:357`, `app.js:9070` |
| `beheer.stamdata` (admin, techlead) | Een klant aanmaken en klantgegevens wijzigen; ook `klant_aanmaken` in de teamkoppeling | `server.mjs:832`, `server.mjs:841`, `urenmcp/mcp.mjs:1412` |
| `werk.gebruiken` (admin, manager, medewerker, techlead), met de flag `werk` | De klantenlijst, klantkaart, feiten en rapporten van het team; de projectstand op het profiel; een rapport bewerken (niet stagiair of partner) | `klanten/team.mjs:66-69`, `klanten/routes.mjs:312`, `klanten/team.mjs:32` |
| `werk.eigen` (stagiair), met de flag `werk` | Alleen klanten met eigen open werk en daarvan alleen zijn eigen tickets en taken | `klanten/team.mjs:71-84`, `server.mjs:334` |
| De eigenaar (`cc.eigenaar` en het adres van `EIGENAAR`) | Agenda en todo's op het profiel; rapporten toevoegen en verwijderen; vertrouwelijke rapporten; het zicht zetten; samenvoegen; Nieuwe klant? | `klanten/routes.mjs:145`, `klanten/routes.mjs:384`, `klanten/routes.mjs:438`, `klanten/documenten.mjs:49-50`, `klanten/team.mjs:64`, `klanten/nieuw.mjs:123`, `server.mjs:316` |
| De projectleider (`project.leider_id`) | Vertrouwelijke rapporten van zijn project | `klanten/documenten.mjs:45` |
| Het agent-account (`ik.agent`) | Geen rapporten, klantreis, projectstand, klantkaart van het team, bewaren of samenvoegen | `klanten/routes.mjs:301`, `klanten/routes.mjs:304`, `klanten/routes.mjs:312`, `klanten/team.mjs:67` |
| De host van het portaal | `/api/werkklant` en `/api/werkklanten` voor wie het recht heeft; `/api/klanten`, `/api/documenten` en `/api/nieuweklant` alleen voor de eigenaar, behalve de PDF bij een meeting | `server.mjs:250`, `server.mjs:288`, `server.mjs:307`, `server.mjs:1550` |

## Functionaliteiten

Eén bestand per functionaliteit, in zes groepen in `functionaliteiten/`: `command-overzicht-en-profiel/` (het scherm in Command), `klantgegevens/` (lezen, herkennen en bewaren), `rapporten/`, `klantkaart-team/` (het portaal), `nieuwe-klant/` en `crm-overstap-en-intern/` (scripts en functies zonder route).

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| KLA-01 | Klantenoverzicht in Command | route aan; scherm doorgestuurd | [kla-01](functionaliteiten/command-overzicht-en-profiel/kla-01-klantenoverzicht-in-command.md) |
| KLA-02 | Klantprofiel in Command | aan | [kla-02](functionaliteiten/command-overzicht-en-profiel/kla-02-klantprofiel-in-command.md) |
| KLA-03 | Laatste contact: mail, agenda en todo's | aan | [kla-03](functionaliteiten/command-overzicht-en-profiel/kla-03-laatste-contact-mail-agenda-en-todos.md) |
| KLA-04 | Klantlogo | aan | [kla-04](functionaliteiten/command-overzicht-en-profiel/kla-04-klantlogo.md) |
| KLA-05 | Integrator en eindklanten op het profiel | aan | [kla-05](functionaliteiten/command-overzicht-en-profiel/kla-05-integrator-en-eindklanten-op-het-profiel.md) |
| KLA-06 | Projectstand per locatie op het profiel | flag `werk` (false) | [kla-06](functionaliteiten/command-overzicht-en-profiel/kla-06-projectstand-per-locatie-op-het-profiel.md) |
| KLA-07 | Inkoop per project op het profiel | aan; bron hangt af van `werk.schrijver` (false); het deel over `klanten/inkoop.mjs` is verplaatst naar ORD-04 | [kla-07](functionaliteiten/command-overzicht-en-profiel/kla-07-inkoop-per-project-op-het-profiel.md) |
| KLA-08 | Klantreis | aan | [kla-08](functionaliteiten/command-overzicht-en-profiel/kla-08-klantreis.md) |
| KLA-09 | Koppelvoorstellen naar een Notion-klant | aan | [kla-09](functionaliteiten/command-overzicht-en-profiel/kla-09-koppelvoorstellen-naar-een-notion-klant.md) |
| KLA-10 | Klantgegevens lezen uit Notion of PostgreSQL | aan; bron hangt af van `crm.postgres` en `crm.klanttabel` (beide false) | [kla-10](functionaliteiten/klantgegevens/kla-10-klantgegevens-lezen-uit-notion-of-postgresql.md) |
| KLA-11 | Mail en agenda per klant herkennen zonder gok | aan | [kla-11](functionaliteiten/klantgegevens/kla-11-mail-en-agenda-per-klant-herkennen.md) |
| KLA-12 | Tier volgt uit de Care-contracten | aan | [kla-12](functionaliteiten/klantgegevens/kla-12-tier-volgt-uit-de-care-contracten.md) |
| KLA-13 | Klantprofiel bijwerken | flag `crm.postgres` (false); geen scherm | [kla-13](functionaliteiten/klantgegevens/kla-13-klantprofiel-bijwerken.md) |
| KLA-14 | Contactpersoon toevoegen, bijwerken of weghalen | flag `crm.postgres` (false); geen scherm | [kla-14](functionaliteiten/klantgegevens/kla-14-contactpersoon-toevoegen-bijwerken-of-weghalen.md) |
| KLA-15 | Technisch contact aanvinken | flag `crm.postgres` (false) | [kla-15](functionaliteiten/klantgegevens/kla-15-technisch-contact-aanvinken.md) |
| KLA-16 | Een klant aanmaken | aan | [kla-16](functionaliteiten/klantgegevens/kla-16-een-klant-aanmaken.md) |
| KLA-17 | Klantgegevens en factuurgegevens wijzigen | aan | [kla-17](functionaliteiten/klantgegevens/kla-17-klantgegevens-en-factuurgegevens-wijzigen.md) |
| KLA-18 | Klanten samenvoegen | aan | [kla-18](functionaliteiten/klantgegevens/kla-18-klanten-samenvoegen.md) |
| KLA-19 | Rapporten van een klant lezen | aan; geen scherm gevonden | [kla-19](functionaliteiten/rapporten/kla-19-rapporten-van-een-klant-lezen.md) |
| KLA-20 | Rapport toevoegen | aan | [kla-20](functionaliteiten/rapporten/kla-20-rapport-toevoegen.md) |
| KLA-21 | Rapport-PDF openen | aan | [kla-21](functionaliteiten/rapporten/kla-21-rapport-pdf-openen.md) |
| KLA-22 | Rapport verwijderen | aan | [kla-22](functionaliteiten/rapporten/kla-22-rapport-verwijderen.md) |
| KLA-23 | Zicht van een rapport | aan | [kla-23](functionaliteiten/rapporten/kla-23-zicht-van-een-rapport.md) |
| KLA-24 | Rapport openen via de klantkaart van het team | flag `werk` (false) | [kla-24](functionaliteiten/rapporten/kla-24-rapport-openen-via-de-klantkaart-van-het-team.md) |
| KLA-25 | Rapport bewerken als webpagina | flag `werk` (false) | [kla-25](functionaliteiten/rapporten/kla-25-rapport-bewerken-als-webpagina.md) |
| KLA-26 | Klantenlijst van het team | flag `werk` (false) | [kla-26](functionaliteiten/klantkaart-team/kla-26-klantenlijst-van-het-team.md) |
| KLA-27 | Klantkaart van het team | flag `werk` (false) | [kla-27](functionaliteiten/klantkaart-team/kla-27-klantkaart-van-het-team.md) |
| KLA-28 | Vorm: de laatste vijf tickets | flag `werk` (false) | [kla-28](functionaliteiten/klantkaart-team/kla-28-vorm-de-laatste-vijf-tickets.md) |
| KLA-29 | Klantfeiten als databasekaart | flag `werk` (false); geen scherm, alleen Claude | [kla-29](functionaliteiten/klantkaart-team/kla-29-klantfeiten-als-databasekaart.md) |
| KLA-30 | Logo via de klantkaart van het team | flag `werk` (false) | [kla-30](functionaliteiten/klantkaart-team/kla-30-logo-via-de-klantkaart-van-het-team.md) |
| KLA-31 | Signalen Nieuwe klant? lezen | flag `klant.signaal` (false); schaduw `klant.signaal.schaduw` (true) | [kla-31](functionaliteiten/nieuwe-klant/kla-31-signalen-nieuwe-klant-lezen.md) |
| KLA-32 | Maak klant of Hoort bij | flag `klant.signaal` (false) | [kla-32](functionaliteiten/nieuwe-klant/kla-32-maak-klant-of-hoort-bij.md) |
| KLA-33 | Nee, geen klant | flag `klant.signaal` (false) | [kla-33](functionaliteiten/nieuwe-klant/kla-33-nee-geen-klant.md) |
| KLA-34 | De schakelaar van Nieuwe klant? | aan (script) | [kla-34](functionaliteiten/nieuwe-klant/kla-34-de-schakelaar-van-nieuwe-klant.md) |
| KLA-35 | Import uit het Notion-archief | aan (script) | [kla-35](functionaliteiten/crm-overstap-en-intern/kla-35-import-uit-het-notion-archief.md) |
| KLA-36 | Verhuizen naar één klantrecord | aan (script) | [kla-36](functionaliteiten/crm-overstap-en-intern/kla-36-verhuizen-naar-een-klantrecord.md) |
| KLA-37 | Klant en deal voor de offerte-import | aan; geen route | [kla-37](functionaliteiten/crm-overstap-en-intern/kla-37-klant-en-deal-voor-de-offerte-import.md) |
| KLA-38 | Laatste mailcontact voor Opvolgen | aan; geen route | [kla-38](functionaliteiten/crm-overstap-en-intern/kla-38-laatste-mailcontact-voor-opvolgen.md) |
| KLA-39 | Klant per afspraak voor Je dag en urenvoorstellen | aan; alleen in het proces | [kla-39](functionaliteiten/crm-overstap-en-intern/kla-39-klant-per-afspraak-voor-je-dag-en-urenvoorstellen.md) |

De beginwaarden van de flags komen uit de migraties; de stand in productie is `[onbekend]` (zie [open vragen](open-vragen.md)).

Routes per functionaliteit: `GET /api/klanten` (KLA-01, KLA-39), `GET /api/klanten/:id` (KLA-02, KLA-05 tot en met KLA-09), `GET /api/klanten/:id/contact` (KLA-03), `GET /api/klanten/:id/logo` (KLA-04), `POST /api/klanten/:id/profiel` (KLA-13), `POST /api/klanten/:id/contact` (KLA-14), `POST /api/werkklant/:id/technisch` (KLA-15), `POST /api/klanten` (KLA-16), `PUT /api/klanten/:id` (KLA-17), `POST /api/klanten/:id/samenvoegen` (KLA-18), `GET /api/klanten/:id/documenten` (KLA-19), `POST /api/documenten` (KLA-20), `GET /api/documenten/:id/pdf` (KLA-21), `DELETE /api/documenten/:id` (KLA-22), `POST /api/werkklant/:id/documentzicht` (KLA-23), `GET /api/werkklant/:id/document` (KLA-24), `POST /api/werkklant/:id/documenthtml` (KLA-25), `GET /api/werkklanten` (KLA-26), `GET /api/werkklant/:id` (KLA-27, KLA-28), `GET /api/werkklant/:id/feiten` (KLA-29), `GET /api/werkklant/:id/logo` (KLA-30), `GET /api/nieuweklant` (KLA-31), `POST /api/nieuweklant` (KLA-32), `POST /api/nieuweklantnee` (KLA-33).

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens | [gegevens.md](gegevens.md) |
| Regels en harde grenzen | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.

## Wijziging in de indeling (21 december 2026)

Besluit Losseny, 21 december 2026 (*"verdeel scripts per bestand en voer de 11 verplaatsingen door"*). De toewijzing in `scripts/indeling.py` is aangepast; de beschrijvingen in deze module zijn daarbij niet herschreven. De tabel onder Afbakening en bestanden hierboven is op 21 december 2026 bijgewerkt naar de nieuwe toewijzing. De kolom met aantallen telt de bestanden in `functionaliteiten/` die het bestand noemen.

**Weggegaan:**

| Bestand | Ging naar | Genoemd in deze module | Genoemd in de nieuwe module |
|---|---|---|---|
| `klanten/inkoop.mjs` | `orders-en-po` | 1 | 2 |
