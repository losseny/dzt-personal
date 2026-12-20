# Module: Datamodel

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent; verder gegaan op een afgebroken eerdere poging van dezelfde dag), 20 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij. Een aantal met "telling" erbij komt uit zoeken en tellen over de bestanden in `migraties/` op het meetpunt.

## Wat het is

Het datamodel is de database van het portaal: één PostgreSQL-database `dzt_uren` met 385 tabellen in zes schema's, opgebouwd uit 407 genummerde SQL-bestanden in `migraties/`. De gebruiker ziet deze module niet; er is geen scherm, geen menu en geen route. Wat hij doet: bij elke start van de server de migraties toepassen die nog niet zijn toegepast, bewaken dat een toegepast bestand niet is gewijzigd, de laatste migratie kunnen terugdraaien en in de database zelf regels afdwingen (rechten van de app-rol, sloten met triggers, alleen-toevoegen, beveiliging per rij, unieke indexen). Een functionaliteit is hier een deel van het mechanisme (DAT-01 tot en met DAT-07) of een groep tabellen met zijn regels (DAT-08 tot en met DAT-45).

## Afbakening en bestanden

Erbij: de map `migraties/` met `migraties/terug/`; het mechanisme dat ze leest, toepast, terugdraait en keurt; de twee databaserollen; per groep de tabellen met hun regels in de database.

Niet erbij (zie [koppelingen](koppelingen.md)): wat de gebruiker met een tabel doet en welke route hem leest of schrijft (de module die de tabel gebruikt); de server en de pool buiten het migreren (server); inrichten, uitrollen, back-up en herstel (uitrol-en-bewaking); de toetsketen, de toetsdatabase en de rest van de bouwpoort (toetsen-en-poorten); de geheimenopslag (geheimen-en-koppelingen); de inhoud van de vlaggen en de rechten per rol (de module die ze gebruikt en identiteit).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `migraties/*.sql` | 407 migraties, nummers 1 tot en met 1650 | 10766 samen |
| `migraties/terug/*.sql` | 62 terugscripts, nummers 1190 tot en met 1650 | 353 samen |
| `db.mjs` | `openDb`, `migraties`, `neemOver`, `terugMigratie`, `migreer` (bestand van de module server) | 128 |
| `setup.mjs` | Rollen, database, overname en eerste ronde (bestand van uitrol-en-bewaking) | 66 |
| `server.mjs` | Migreren bij de start | 2411 (deel) |
| `uitrol.mjs` | De opdracht `terugmigratie` | 178 (deel) |
| `bouwpoort.mjs`, `bouwpoort.json` | De keuring van de migratiemap | 87 (deel) |
| `toetsdb.mjs` | Het sjabloon met alle migraties | 127 (deel) |
| `toets.mjs` | FUND-01 en FUND-08 | 3108 (deel) |

Routes, taken en schermen van deze module in gedeelde bestanden: geen routes, geen achtergrondtaken met `elke(...)`, geen schermen. In `server.mjs` hoort alleen het blok bij de start erbij (`server.mjs:1694-1707`).

Gelezen, helemaal: `db.mjs`, `setup.mjs`, `bouwpoort.mjs`; de migraties 007, 1190, 1560 en 1650 met hun terugscripts; de migraties die bij Zekerheid in de groepsbestanden als "helemaal" staan. De groepsbestanden DAT-08 tot en met DAT-45 komen uit de eerdere poging; in deze ronde zijn ze nagelopen met een controle van alle 384 regels "Gemaakt in" en alle 46 triggers tegen de code, met een controle of elke genoemde regel bestaat (vier bereiken hersteld) en met de hand op regels van de migraties 001, 004, 007, 502, 1013 en 1080 en van `backup.mjs`.

Gelezen, deels: `server.mjs` (1690-1712 en de regels met `openDb` en `migreer`); `uitrol.mjs` (1-20, 85-100, 129-172); `toetsdb.mjs` (1-30, 60-115); `toets.mjs` (30-100); `herstelproef.mjs` (50-66); `harvest.mjs` (190-205); `backup.mjs` (130-160); `migraties/001-basis.sql` (1-30, 70-90); `migraties/002-geld-en-minuten.sql` (1-21); `CLAUDE.md` (64-66, 102-104, 430, 1105, 3083-3084); `docs/ARCHITECTURE.md` (71-76); de overige migraties op de regels die de groepsbestanden noemen.

Niet gelezen: de meeste migraties regel voor regel (zie [open vragen](open-vragen.md)); 59 van de 62 terugscripts; de toetsen van modules; `docs/DZT-Command-Center-Bouwplan-Claude-Code.md` (het bouwplan waar `db.mjs:87` naar verwijst); de plannen in `plannen/` waar het commentaar van migraties naar verwijst (die staan buiten de repo).

Geen bestand voor achtergrondtaken: de module heeft geen taak in `server.mjs` of `achtergrond.mjs`; migreren gebeurt alleen bij een start of een opdracht. Geen bestand voor offline en toestellen: de module bewaart niets op een toestel.

## Wie mag wat

Dit zijn rollen van de database, niet van het portaal. Welke rechten een rol van het portaal heeft staat in `rol_permissie` ([DAT-09](functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md)) en bij de module identiteit.

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| `dzt_uren_eigenaar` (eigenaar-rol) | Bezit de database en de tabellen; draait migraties, terugscripts en de import; geen grens op de duur van een statement. Valt wel onder triggers en onder beveiliging per rij met FORCE | `db.mjs:13`, `db.mjs:20`, `db.mjs:31`, `db.mjs:58-60`; `migraties/004-audit-en-idempotentie.sql:14-18`; `migraties/502-fit.sql:145` |
| `dzt_uren` (app-rol) | Lezen, toevoegen, wijzigen en wissen op tabellen in `public`, min wat een migratie intrekt; in andere schema's alleen wat een migratie uitdeelt; bezit niets | `migraties/007-rechten-runtime-rol.sql:7-15`; `db.mjs:54`; [rechten van de app-rol](regels-en-grenzen/rechten-van-de-app-rol.md) |
| `dzt_uren` op `schema_migratie`, `rol_permissie`, `feature_flag` | Alleen lezen | `migraties/007-rechten-runtime-rol.sql:15` |
| `dzt_uren` op `audit_event` | Lezen en toevoegen | `migraties/007-rechten-runtime-rol.sql:13` |
| De superuser `postgres` | Alleen bij het inrichten: rollen en database maken en de overname | `setup.mjs:32-33`, `setup.mjs:56-59` |
| Wie op de server een opdracht kan draaien | `npm run setup`, `npm run terugmigratie`, achter het productieslot | `setup.mjs:17`, `uitrol.mjs:156` |
| PUBLIC | Geen `CREATE` op het schema `public`; geen toegang tot de privé-schema's | `db.mjs:60`; `migraties/502-fit.sql:8-9` |

## Functionaliteiten

Eén bestand per functionaliteit. Omdat het er meer dan dertig zijn, staan ze in submappen van `functionaliteiten/`:

| Submap | Functionaliteiten | Inhoud |
|---|---|---|
| `mechanisme/` | DAT-01 tot en met DAT-07 | Lezen, toepassen, bewaken, terugdraaien, rollen, keuren, patronen |
| `platform/` | DAT-08 tot en met DAT-14 | Stamdata, identiteit, audit, vlaggen, koppelingen, push, beveiliging |
| `uren-en-geld/` | DAT-15 tot en met DAT-21 | Uren, ritten, verlof, facturen, bank, finance, inkoop |
| `sales/` | DAT-22 tot en met DAT-26 | Kansen, offertes, webofferte, producten, marketing |
| `klanten/` | DAT-27 tot en met DAT-29 | Klantdossier, care, klantportaal |
| `werk/` | DAT-30 tot en met DAT-33 | Tickets, projecten, projectdocumentatie, oplevering |
| `mail-en-communicatie/` | DAT-34 tot en met DAT-38 | Mail, inbox, chat, delen |
| `kantoor-en-team/` | DAT-39 tot en met DAT-43 | Kantoor, team, notities, locatie, learning |
| `prive/` | DAT-44 en DAT-45 | Privé-schema's en strategie (alleen namen en regels van de database) |

De Stand in v1 van een groep tabellen is "aan": de tabellen ontstaan bij elke start door het toepassen van alle migraties (`server.mjs:1701-1703`). Of een onderdeel dat de tabellen gebruikt achter een vlag staat, staat bij de module van dat onderdeel. Of een tabel in productie gevuld is, is `[onbekend]`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| DAT-01 | Migratiebestanden lezen en ordenen | aan | [dat-01-migratiebestanden-lezen-en-ordenen.md](functionaliteiten/mechanisme/dat-01-migratiebestanden-lezen-en-ordenen.md) |
| DAT-02 | Migraties toepassen | aan | [dat-02-migraties-toepassen.md](functionaliteiten/mechanisme/dat-02-migraties-toepassen.md) |
| DAT-03 | Een toegepaste migratie die op schijf is gewijzigd, breekt de start af | aan | [dat-03-een-toegepaste-migratie-is-gewijzigd.md](functionaliteiten/mechanisme/dat-03-een-toegepaste-migratie-is-gewijzigd.md) |
| DAT-04 | De laatste migratie terugdraaien | aan; 62 van de 407 migraties hebben een terugscript | [dat-04-de-laatste-migratie-terugdraaien.md](functionaliteiten/mechanisme/dat-04-de-laatste-migratie-terugdraaien.md) |
| DAT-05 | Twee databaserollen, de overname en de standaardrechten | aan | [dat-05-twee-databaserollen-en-de-overname.md](functionaliteiten/mechanisme/dat-05-twee-databaserollen-en-de-overname.md) |
| DAT-06 | De migratiemap keuren voor de toetsen | aan; de grens `terug_vanaf` (1659) ligt boven de hoogste migratie | [dat-06-de-migratiemap-keuren.md](functionaliteiten/mechanisme/dat-06-de-migratiemap-keuren.md) |
| DAT-07 | Vaste patronen in een migratie | aan | [dat-07-vaste-patronen-in-een-migratie.md](functionaliteiten/mechanisme/dat-07-vaste-patronen-in-een-migratie.md) |
| DAT-08 | Stamdata: gebruikers, klanten, projecten en taken (5 tabellen) | aan | [dat-08-stamdata.md](functionaliteiten/platform/dat-08-stamdata.md) |
| DAT-09 | Identiteit, rollen en rechten (9 tabellen) | aan | [dat-09-identiteit-rollen-en-rechten.md](functionaliteiten/platform/dat-09-identiteit-rollen-en-rechten.md) |
| DAT-10 | Audit, idempotentie en het logboek van migraties (3 tabellen) | aan | [dat-10-audit-en-idempotentie.md](functionaliteiten/platform/dat-10-audit-en-idempotentie.md) |
| DAT-11 | Vlaggen, instellingen en bedrijfsgegevens (3 tabellen) | aan | [dat-11-vlaggen-en-instellingen.md](functionaliteiten/platform/dat-11-vlaggen-en-instellingen.md) |
| DAT-12 | Externe koppelingen en het Notion-archief (4 tabellen) | aan | [dat-12-externe-koppelingen-en-archief.md](functionaliteiten/platform/dat-12-externe-koppelingen-en-archief.md) |
| DAT-13 | Push en meldingen (5 tabellen) | aan | [dat-13-push-en-meldingen.md](functionaliteiten/platform/dat-13-push-en-meldingen.md) |
| DAT-14 | Beveiliging: de securitybot (6 tabellen) | aan | [dat-14-beveiliging.md](functionaliteiten/platform/dat-14-beveiliging.md) |
| DAT-15 | Uren (11 tabellen) | aan | [dat-15-uren.md](functionaliteiten/uren-en-geld/dat-15-uren.md) |
| DAT-16 | Ritten, reizen en declaraties (11 tabellen) | aan | [dat-16-ritten-reizen-en-declaraties.md](functionaliteiten/uren-en-geld/dat-16-ritten-reizen-en-declaraties.md) |
| DAT-17 | Verlof, payroll en HR (5 tabellen) | aan | [dat-17-verlof-payroll-en-hr.md](functionaliteiten/uren-en-geld/dat-17-verlof-payroll-en-hr.md) |
| DAT-18 | Facturen en de overdracht naar de boekhouding (9 tabellen) | aan | [dat-18-facturen.md](functionaliteiten/uren-en-geld/dat-18-facturen.md) |
| DAT-19 | Bank, Amex en geldcategorieën (9 tabellen) | aan | [dat-19-bank-amex-en-geldcategorieen.md](functionaliteiten/uren-en-geld/dat-19-bank-amex-en-geldcategorieen.md) |
| DAT-20 | Het schema finance (financieel dashboard) (6 tabellen) | aan | [dat-20-schema-finance.md](functionaliteiten/uren-en-geld/dat-20-schema-finance.md) |
| DAT-21 | Inkoop, orders en leveranciers (11 tabellen) | aan | [dat-21-inkoop-orders-en-leveranciers.md](functionaliteiten/uren-en-geld/dat-21-inkoop-orders-en-leveranciers.md) |
| DAT-22 | Sales: kansen, opvolgen, leads en aanvragen (12 tabellen) | aan | [dat-22-sales-kansen-en-acquisitie.md](functionaliteiten/sales/dat-22-sales-kansen-en-acquisitie.md) |
| DAT-23 | Offertes en offerteversies (6 tabellen) | aan | [dat-23-offertes.md](functionaliteiten/sales/dat-23-offertes.md) |
| DAT-24 | De offerte als webpagina en de persoonlijke link (12 tabellen) | aan | [dat-24-webofferte-en-offertelink.md](functionaliteiten/sales/dat-24-webofferte-en-offertelink.md) |
| DAT-25 | Producten, prijzen en scope (10 tabellen) | aan | [dat-25-producten-prijzen-en-scope.md](functionaliteiten/sales/dat-25-producten-prijzen-en-scope.md) |
| DAT-26 | Marketing en content (5 tabellen) | aan | [dat-26-marketing-en-content.md](functionaliteiten/sales/dat-26-marketing-en-content.md) |
| DAT-27 | Klanten: documenten, contacten en dossier (7 tabellen) | aan | [dat-27-klanten-en-klantdossier.md](functionaliteiten/klanten/dat-27-klanten-en-klantdossier.md) |
| DAT-28 | Care-contracten, klantreis en storingen (6 tabellen) | aan | [dat-28-care-en-storingen.md](functionaliteiten/klanten/dat-28-care-en-storingen.md) |
| DAT-29 | Klantportaal en de login van klanten (10 tabellen) | aan | [dat-29-klantportaal-en-klantlogin.md](functionaliteiten/klanten/dat-29-klantportaal-en-klantlogin.md) |
| DAT-30 | Tickets en support (27 tabellen) | aan | [dat-30-tickets-en-support.md](functionaliteiten/werk/dat-30-tickets-en-support.md) |
| DAT-31 | Projecten: fases, taken en log (13 tabellen) | aan | [dat-31-projecten.md](functionaliteiten/werk/dat-31-projecten.md) |
| DAT-32 | Projectdocumentatie (12 tabellen) | aan | [dat-32-projectdocumentatie.md](functionaliteiten/werk/dat-32-projectdocumentatie.md) |
| DAT-33 | Oplevering, licenties en documenten (13 tabellen) | aan | [dat-33-oplevering-licenties-en-documenten.md](functionaliteiten/werk/dat-33-oplevering-licenties-en-documenten.md) |
| DAT-34 | Mail: mailboxen, gesprekken en de koppeling met Gmail (21 tabellen) | aan | [dat-34-mail-kern.md](functionaliteiten/mail-en-communicatie/dat-34-mail-kern.md) |
| DAT-35 | Mail: concepten, handtekeningen en versturen (9 tabellen) | aan | [dat-35-mail-concepten-en-versturen.md](functionaliteiten/mail-en-communicatie/dat-35-mail-concepten-en-versturen.md) |
| DAT-36 | Mail: bakken, weging, regels en acties (15 tabellen) | aan | [dat-36-mail-sorteren-wegen-en-regels.md](functionaliteiten/mail-en-communicatie/dat-36-mail-sorteren-wegen-en-regels.md) |
| DAT-37 | Mail aan werk: projecten, tickets, ketens en todo's (10 tabellen) | aan | [dat-37-mail-naar-werk.md](functionaliteiten/mail-en-communicatie/dat-37-mail-naar-werk.md) |
| DAT-38 | Inbox, chat, eigen todo, delen en bellen (11 tabellen) | aan | [dat-38-inbox-chat-en-delen.md](functionaliteiten/mail-en-communicatie/dat-38-inbox-chat-en-delen.md) |
| DAT-39 | Kantoor en assistent (20 tabellen) | aan | [dat-39-kantoor-en-assistent.md](functionaliteiten/kantoor-en-team/dat-39-kantoor-en-assistent.md) |
| DAT-40 | Team: profiel, feedback, releases en AI-werknemers (11 tabellen) | aan | [dat-40-team-feedback-en-releases.md](functionaliteiten/kantoor-en-team/dat-40-team-feedback-en-releases.md) |
| DAT-41 | Notities, kennisbank en verslagen (13 tabellen) | aan | [dat-41-notities-kennis-en-verslag.md](functionaliteiten/kantoor-en-team/dat-41-notities-kennis-en-verslag.md) |
| DAT-42 | Locatie en aanwezigheid (6 tabellen) | aan | [dat-42-locatie-en-aanwezigheid.md](functionaliteiten/kantoor-en-team/dat-42-locatie-en-aanwezigheid.md) |
| DAT-43 | Het schema learning en het seizoen (18 tabellen) | aan | [dat-43-learning-en-seizoen.md](functionaliteiten/kantoor-en-team/dat-43-learning-en-seizoen.md) |
| DAT-44 | De privé-schema's van de eigenaar (18 tabellen) | aan | [dat-44-prive-schemas.md](functionaliteiten/prive/dat-44-prive-schemas.md) |
| DAT-45 | Strategie (3 tabellen) | aan | [dat-45-strategie.md](functionaliteiten/prive/dat-45-strategie.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Gegevens: alle tabellen per groep, schema's, eenheden | [gegevens.md](gegevens.md) |
| Regels en grenzen (wijzer en regels van het mechanisme) | [regels-en-grenzen/regels-en-grenzen.md](regels-en-grenzen/regels-en-grenzen.md) |
| Rechten van de app-rol per tabel | [regels-en-grenzen/rechten-van-de-app-rol.md](regels-en-grenzen/rechten-van-de-app-rol.md) |
| Triggers | [regels-en-grenzen/triggers.md](regels-en-grenzen/triggers.md) |
| Functies in de database | [regels-en-grenzen/functies-in-de-database.md](regels-en-grenzen/functies-in-de-database.md) |
| Beveiliging per rij | [regels-en-grenzen/beveiliging-per-rij.md](regels-en-grenzen/beveiliging-per-rij.md) |
| Unieke indexen | [regels-en-grenzen/unieke-indexen.md](regels-en-grenzen/unieke-indexen.md) |
| Instellingen per transactie | [regels-en-grenzen/instellingen-per-transactie.md](regels-en-grenzen/instellingen-per-transactie.md) |
| Flags en instellingen | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Koppelingen | [koppelingen.md](koppelingen.md) |
| Herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen en niet onderzocht | [open-vragen.md](open-vragen.md) |
| Elke migratie met wat hij maakt (wijzer) | [migraties-per-nummerblok/migraties-per-nummerblok.md](migraties-per-nummerblok/migraties-per-nummerblok.md) |
| Migraties 1 tot en met 99 | [migraties-0001-0099.md](migraties-per-nummerblok/migraties-0001-0099.md) |
| Migraties 100 tot en met 199 | [migraties-0100-0199.md](migraties-per-nummerblok/migraties-0100-0199.md) |
| Migraties 200 tot en met 299 | [migraties-0200-0299.md](migraties-per-nummerblok/migraties-0200-0299.md) |
| Migraties 300 tot en met 399 | [migraties-0300-0399.md](migraties-per-nummerblok/migraties-0300-0399.md) |
| Migraties 400 tot en met 499 | [migraties-0400-0499.md](migraties-per-nummerblok/migraties-0400-0499.md) |
| Migraties 500 tot en met 599 | [migraties-0500-0599.md](migraties-per-nummerblok/migraties-0500-0599.md) |
| Migraties 600 tot en met 699 | [migraties-0600-0699.md](migraties-per-nummerblok/migraties-0600-0699.md) |
| Migraties 700 tot en met 799 | [migraties-0700-0799.md](migraties-per-nummerblok/migraties-0700-0799.md) |
| Migraties 800 tot en met 899 | [migraties-0800-0899.md](migraties-per-nummerblok/migraties-0800-0899.md) |
| Migraties 900 tot en met 999 | [migraties-0900-0999.md](migraties-per-nummerblok/migraties-0900-0999.md) |
| Migraties 1000 tot en met 1099 | [migraties-1000-1099.md](migraties-per-nummerblok/migraties-1000-1099.md) |
| Migraties 1100 tot en met 1199 | [migraties-1100-1199.md](migraties-per-nummerblok/migraties-1100-1199.md) |
| Migraties 1200 tot en met 1299 | [migraties-1200-1299.md](migraties-per-nummerblok/migraties-1200-1299.md) |
| Migraties 1300 tot en met 1399 | [migraties-1300-1399.md](migraties-per-nummerblok/migraties-1300-1399.md) |
| Migraties 1400 tot en met 1499 | [migraties-1400-1499.md](migraties-per-nummerblok/migraties-1400-1499.md) |
| Migraties 1500 tot en met 1599 | [migraties-1500-1599.md](migraties-per-nummerblok/migraties-1500-1599.md) |
| Migraties 1600 tot en met 1699 | [migraties-1600-1699.md](migraties-per-nummerblok/migraties-1600-1699.md) |

De ingangen voor het vervolgonderzoek staan onderaan elk bestand van een functionaliteit.
