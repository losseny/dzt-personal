# DAT-08 Stamdata: gebruikers, klanten, projecten en taken

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De vijf basistabellen uit de eerste migratie waar bijna elke andere tabel naar verwijst: accounts, klanten, taken, projecten en welke taak bij welk project hoort. Elke tabel heeft een kolom `harvest_id` en een kolom `harvest` met het ruwe record uit de import (`migraties/001-basis.sql:2-3`).
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/001-basis.sql`. Later gewijzigd met ALTER TABLE in `migraties/003-identiteit-en-rechten.sql:3`, `migraties/010-agenda-per-persoon.sql:4`, `migraties/011-facturen.sql:11`, `migraties/026-klant-taal.sql:3`, `migraties/027-klant-via.sql:4`, `migraties/401-google-login.sql:4`, `migraties/951-scherm.sql:19`, `migraties/961-learning.sql:18`, `migraties/1013-termijnen-en-verwijderen.sql:9`, `migraties/1014-rollen-team.sql:5`, `migraties/1020-werk.sql:9`, `migraties/1046-projectsoort.sql:5`, `migraties/1139-partner.sql:5`, `migraties/1160-marketing.sql:8`, `migraties/1165-projectsoort-levering.sql:7`, `migraties/1189-klantportaal.sql:9`, `migraties/1191-documenten.sql:6`, `migraties/1192-projectlog.sql:5`, `migraties/1196-kantoorscherm.sql:5`, `migraties/1231-project-uitvoerder.sql:3`, `migraties/1242-klant-alleen-offertes.sql:4`, `migraties/1262-projectsoort-tender.sql:3`, `migraties/1275-reisbudget-verslag-web.sql:10`, `migraties/1282-integrator-per-project.sql:9`, `migraties/1283-klantprofiel-en-contacten.sql:6`, `migraties/1284-juridische-naam.sql:5`, `migraties/1292-reisuur-tarief.sql:3`, `migraties/1310-care-maand-en-mail.sql:37`, `migraties/1331-project-auto.sql:5`, `migraties/1334-klant-factuur-email.sql:3`, `migraties/1359-project-alias-doc-geinstalleerd.sql:5`, `migraties/1650-autovacuum-drukke-tabellen.sql:10` (per bestand de eerste regel).
- **Regels:**
  - `gebruiker.email` is uniek, in kleine letters en heeft de vorm van een adres (`migraties/001-basis.sql:7`).
  - `gebruiker.rol` is een vaste lijst in een CHECK. De lijst is zeven keer vervangen: `migraties/951-scherm.sql:19-20`, `migraties/961-learning.sql:18-19`, `migraties/1014-rollen-team.sql:5-6`, `migraties/1139-partner.sql:5-6`, `migraties/1160-marketing.sql:8-9`, `migraties/1189-klantportaal.sql:9-10`, `migraties/1196-kantoorscherm.sql:5-6`. De laatste lijst: `admin`, `manager`, `medewerker`, `finance`, `agent`, `stagiair`, `techlead`, `partner`, `marketing`, `klant`, `kantoorscherm` (`migraties/1196-kantoorscherm.sql:6`).
  - Een account hangt aan de identiteit van Access met `access_issuer` en `access_subject`: samen uniek en altijd allebei gevuld of allebei leeg (`migraties/003-identiteit-en-rechten.sql:3-5`).
  - Een project hoort bij precies één klant (`migraties/001-basis.sql:37`). Een project krijgt later een facturatiemodel uit een vaste lijst (`migraties/011-facturen.sql:7-8`) en een leider, streefdatum, afgerond-datum, `on_hold` en `row_version` (`migraties/1020-werk.sql:9-10`).
  - Een klant krijgt later factuurgegevens met een betaaltermijn van 0 tot en met 120 dagen en een btw-behandeling uit een vaste lijst (`migraties/011-facturen.sql:11-13`).
  - Migratie 008 rekent de rol van elk account opnieuw uit het bewaarde Harvest-record en schrijft daarvan één regel in de audit (`migraties/008-rollen-uit-harvest.sql:4-12`).
  - Bij elke start van de server wordt het account van de eigenaar toegevoegd als het ontbreekt (`server.mjs:1705`; naam en adres niet overgenomen).
  - De tabel `project` heeft een eigen instelling voor autovacuum (`migraties/1650-autovacuum-drukke-tabellen.sql:10`).
- **Gegevens:** 5 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), acquisitie, amex, beveiliging, care, chat, dag, declaraties, deel, docmap, documenten, eigentodo, financien, groei, hr, huisstijl, inkoop, inkooporder, kantoor, kantoorscherm, ketens, klanten, klantportaal, klus, learning, licentie, locatie, mail, marketing, neryx, ontvangst, oplevering, opvolgen, orders, pakbon, payroll, po, profiel, regels, rinkel, salesapp, salesdb, scherm, scope, scripts, seizoen, stemnotitie, strategie, team, teambord, urenapp, urenmcp, vandaag, verlof, verslag, voortgang, vraagdzt, webofferte, werk, werknemers, wieiswaar, zoek.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/001-basis.sql` (helemaal); `migraties/003-identiteit-en-rechten.sql` (helemaal); `migraties/008-rollen-uit-harvest.sql` (helemaal); `migraties/011-facturen.sql:1-22`; `migraties/1020-werk.sql:1-32`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `gebruiker` | `migraties/001-basis.sql:5` | `id`, `email`, `naam`, `rol`, `actief`, `uren_week`, `harvest_id`, `harvest` | alles (lezen, toevoegen, wijzigen, wissen) |
| `klant` | `migraties/001-basis.sql:16` | `id`, `naam`, `adres`, `valuta`, `actief`, `harvest_id`, `harvest` | alles (lezen, toevoegen, wijzigen, wissen) |
| `taak` | `migraties/001-basis.sql:26` | `id`, `naam`, `factureerbaar`, `actief`, `harvest_id`, `harvest` | alles (lezen, toevoegen, wijzigen, wissen) |
| `project` | `migraties/001-basis.sql:35` | `id`, `klant_id`, `naam`, `code`, `factureerbaar`, `actief`, `harvest_id`, `harvest` | alles (lezen, toevoegen, wijzigen, wissen) |
| `project_taak` | `migraties/001-basis.sql:47` | `project_id`, `taak_id`, `factureerbaar`, `actief`, `harvest_id`, `harvest` | alles (lezen, toevoegen, wijzigen, wissen) |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `001-basis.sql` | `migraties/001-basis.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
