# DAT-44 De privé-schema's van de eigenaar

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Drie eigen schema's voor onderdelen die alleen voor de eigenaar zijn: `personal_fit`, `personal_verbouwing` en `personal_groei`. Alleen de namen van de tabellen en de regels van de database zijn overgenomen, niets van de inhoud.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/502-fit.sql`, `migraties/602-verbouwing.sql`, `migraties/605-groei.sql`, `migraties/607-groei-leren.sql`, `migraties/609-groei-leren-vraag.sql`, `migraties/1010-groei-rapport.sql`. Later gewijzigd met ALTER TABLE in `migraties/608-groei-antwoord.sql:4` (per bestand de eerste regel).
- **Regels:**
  - Elk schema is voor PUBLIC dichtgezet (`migraties/502-fit.sql:8-9`, `migraties/602-verbouwing.sql:9-10`, `migraties/605-groei.sql:9-10`).
  - Elke tabel heeft beveiliging per rij met FORCE, zodat ook de eigenaar-rol van de tabel eronder valt. De regel vergelijkt de kolom `owner_id` met een instelling per transactie: `fit.owner_id` (`migraties/502-fit.sql:143-146`), `verbouwing.owner_id` (`migraties/602-verbouwing.sql:48-52`) en `groei.owner_id` (`migraties/605-groei.sql:61-65`).
  - De code zet die instellingen per transactie (`fit/opslag.mjs:25`, `verbouwing/routes.mjs:41`, `groei/routes.mjs:65`).
  - Migratie 502 breekt af als de rol `dzt_uren` superuser is of BYPASSRLS heeft (`migraties/502-fit.sql:149-151`).
  - De rechten voor `dzt_uren` op deze schema's staan buiten een blok dat eerst kijkt of de rol bestaat (`migraties/502-fit.sql:154-156`, `migraties/602-verbouwing.sql:56-58`, `migraties/605-groei.sql:69-70`).
  - De bedrijfsback-up slaat deze schema's over (`backup.mjs:135-136`); ze gaan elk in een eigen lokale dump (`backup.mjs:144`, `backup.mjs:151`, `backup.mjs:158`).
  - Volgens het commentaar schrijven deze onderdelen niet in `audit_event` en `command_receipt` (`migraties/605-groei.sql:7`).
- **Gegevens:** 18 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: fit, groei, kantoor, scripts, verbouwing.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/502-fit.sql:1-16` en `:136-158`; `migraties/602-verbouwing.sql:45-58`; `migraties/605-groei.sql:1-12` en `:56-70`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `personal_fit.programs` | `migraties/502-fit.sql:17` | niet overgenomen (5 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_fit.sessions` | `migraties/502-fit.sql:33` | niet overgenomen (12 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_fit.calendar_links` | `migraties/502-fit.sql:58` | niet overgenomen (8 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_fit.checkins` | `migraties/502-fit.sql:74` | niet overgenomen (11 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_fit.commands` | `migraties/502-fit.sql:95` | niet overgenomen (6 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_fit.sync_state` | `migraties/502-fit.sql:111` | niet overgenomen (5 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_verbouwing.woning` | `migraties/602-verbouwing.sql:12` | niet overgenomen (3 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_verbouwing.stap` | `migraties/602-verbouwing.sql:19` | niet overgenomen (5 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_verbouwing.taak` | `migraties/602-verbouwing.sql:28` | niet overgenomen (13 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_groei.roadmap` | `migraties/605-groei.sql:13` | niet overgenomen (4 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_groei.fase` | `migraties/605-groei.sql:21` | niet overgenomen (7 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_groei.stap` | `migraties/605-groei.sql:33` | niet overgenomen (13 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_groei.afvink` | `migraties/605-groei.sql:51` | niet overgenomen (3 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_groei.leer_boek` | `migraties/607-groei-leren.sql:8` | niet overgenomen (12 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_groei.leer_stuk` | `migraties/607-groei-leren.sql:27` | niet overgenomen (19 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_groei.leer_herhaal` | `migraties/607-groei-leren.sql:52` | niet overgenomen (5 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `personal_groei.leer_vraag` | `migraties/609-groei-leren-vraag.sql:5` | niet overgenomen (8 kolommen) | lezen, toevoegen |
| `personal_groei.rapport` | `migraties/1010-groei-rapport.sql:5` | niet overgenomen (8 kolommen) | lezen, toevoegen, wijzigen |

## Beveiliging per rij

| Tabel | Soort | Vindplaats | Regels (naam en handeling) |
|---|---|---|---|
| `personal_fit.programs` | FORCE | `migraties/502-fit.sql:145` | `fit_owner` (ALL, `migraties/502-fit.sql:146`) |
| `personal_fit.sessions` | FORCE | `migraties/502-fit.sql:145` | `fit_owner` (ALL, `migraties/502-fit.sql:146`) |
| `personal_fit.calendar_links` | FORCE | `migraties/502-fit.sql:145` | `fit_owner` (ALL, `migraties/502-fit.sql:146`) |
| `personal_fit.checkins` | FORCE | `migraties/502-fit.sql:145` | `fit_owner` (ALL, `migraties/502-fit.sql:146`) |
| `personal_fit.commands` | FORCE | `migraties/502-fit.sql:145` | `fit_owner` (ALL, `migraties/502-fit.sql:146`) |
| `personal_fit.sync_state` | FORCE | `migraties/502-fit.sql:145` | `fit_owner` (ALL, `migraties/502-fit.sql:146`) |
| `personal_verbouwing.woning` | FORCE | `migraties/602-verbouwing.sql:50` | `eigenaar` (ALL, `migraties/602-verbouwing.sql:51`) |
| `personal_verbouwing.stap` | FORCE | `migraties/602-verbouwing.sql:50` | `eigenaar` (ALL, `migraties/602-verbouwing.sql:51`) |
| `personal_verbouwing.taak` | FORCE | `migraties/602-verbouwing.sql:50` | `eigenaar` (ALL, `migraties/602-verbouwing.sql:51`) |
| `personal_groei.roadmap` | FORCE | `migraties/605-groei.sql:63` | `eigenaar` (ALL, `migraties/605-groei.sql:64`) |
| `personal_groei.fase` | FORCE | `migraties/605-groei.sql:63` | `eigenaar` (ALL, `migraties/605-groei.sql:64`) |
| `personal_groei.stap` | FORCE | `migraties/605-groei.sql:63` | `eigenaar` (ALL, `migraties/605-groei.sql:64`) |
| `personal_groei.afvink` | FORCE | `migraties/605-groei.sql:63` | `eigenaar` (ALL, `migraties/605-groei.sql:64`) |
| `personal_groei.leer_boek` | FORCE | `migraties/607-groei-leren.sql:66` | `eigenaar` (ALL, `migraties/607-groei-leren.sql:67`) |
| `personal_groei.leer_stuk` | FORCE | `migraties/607-groei-leren.sql:66` | `eigenaar` (ALL, `migraties/607-groei-leren.sql:67`) |
| `personal_groei.leer_herhaal` | FORCE | `migraties/607-groei-leren.sql:66` | `eigenaar` (ALL, `migraties/607-groei-leren.sql:67`) |
| `personal_groei.leer_vraag` | FORCE | `migraties/609-groei-leren-vraag.sql:18` | `eigenaar` (ALL, `migraties/609-groei-leren-vraag.sql:19`) |
| `personal_groei.rapport` | FORCE | `migraties/1010-groei-rapport.sql:17` | `eigenaar` (ALL, `migraties/1010-groei-rapport.sql:18`) |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `502-fit.sql` | `migraties/502-fit.sql:1` |
| migratie `602-verbouwing.sql` | `migraties/602-verbouwing.sql:1` |
| migratie `605-groei.sql` | `migraties/605-groei.sql:1` |
| migratie `607-groei-leren.sql` | `migraties/607-groei-leren.sql:1` |
| migratie `609-groei-leren-vraag.sql` | `migraties/609-groei-leren-vraag.sql:1` |
| migratie `1010-groei-rapport.sql` | `migraties/1010-groei-rapport.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
