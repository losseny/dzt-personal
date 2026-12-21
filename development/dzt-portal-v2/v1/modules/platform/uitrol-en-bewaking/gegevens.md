# Uitrol en bewaking: gegevens

**Module:** [Uitrol en bewaking](uitrol-en-bewaking.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De module heeft geen eigen tabellen. Haar stand staat in bestanden op de server. De tabellen hieronder leest of raakt zij van andere modules.

## Tabellen

| Tabel | Wat erin staat | Gemaakt in (migratie) | Gelezen of geschreven door |
|---|---|---|---|
| `schema_migratie` | Welke migraties zijn toegepast | geen migratie; gemaakt in `db.mjs:95` | gelezen in `uitrol.mjs:164` en `herstelproef.mjs:60`; een rij gewist via `terugMigratie` (`db.mjs:80`) |
| `factuur`, `factuur_regel`, `factuur_teller` | Facturen, hun regels en de teller per jaar | `migraties/011-facturen.sql:22`, `:52`, `:72` | gelezen door `pg_dump` in de lichte factuurback-up (`backup.mjs:237`, `backup.mjs:252-253`) |
| `locatie_aanwezig` | De stand van aanwezigheid | `migraties/701-locatie-aanwezig.sql:16` | bewust zonder data in de dump (`backup.mjs:28`, `backup.mjs:137`); overgeslagen in de herstelproef (`herstelproef.mjs:103`) |
| `offerte_versie` | Uitgegeven offerteversies met de PDF en `pdf_sha256` | `migraties/005-offerteversies.sql:14` | gelezen in de herstelproef (`herstelproef.mjs:62-64`) |
| `gmail_connections` | Gmail-koppelingen met het versleutelde token | `migraties/104-mail-gmail.sql:15` | gelezen in de herstelproef (`herstelproef.mjs:68-69`) |
| `projectdoc` | Projectdocumentatie met een versleuteld wachtwoordveld | `migraties/1138-projectdoc.sql:6` | gelezen in de herstelproef (`herstelproef.mjs:82-83`) |
| `mail_drafts`, `mail_draft_revisions` | Mailconcepten en hun revisies | `migraties/106-mail-concepten.sql:22`, `:54` | gelezen in de herstelproef (`herstelproef.mjs:93-95`) |
| `feature_flag` | De vlaggen | `migraties/006-koppelingen-en-flags.sql:3` | geschreven door de schakelscripts in `scripts/` (`scripts/kantoor.mjs:48`) en door de proefserver in de wegwerpdatabase (`scripts/proef.mjs:131`) |
| `gebruiker` | Accounts | `migraties/001-basis.sql:5` | de start van de server maakt het account van de eigenaar als het ontbreekt (`server.mjs:1705`, module server); de proefserver vult proefaccounts (`scripts/proef.mjs:49`) |
| Alle tabellen in `public` | | | geteld in de herstelproef, in het wegwerpcluster en in de bron (`herstelproef.mjs:55-57`, `herstelproef.mjs:102-105`); gelezen door `pg_dump` (`backup.mjs:136`) |
| Schema's `personal_fit`, `personal_verbouwing`, `personal_groei` | Privé; inhoud niet beschreven | `migraties/502-fit.sql:8`, `migraties/602-verbouwing.sql:9`, `migraties/605-groei.sql:9` | uitgesloten van de bedrijfsdump, elk in een eigen lokale dump (`backup.mjs:136`, `backup.mjs:141-160`) |
| `pg_roles`, `pg_database`, `pg_tables` | Systeemtabellen van PostgreSQL | | `setup.mjs:39`, `setup.mjs:52`, `herstelproef.mjs:55` |

## Bestanden op de server

| Bestand of map | Wat erin staat | Geschreven door | Gelezen door |
|---|---|---|---|
| `logs/server-JJJJ-MM-DD.log` | De uitvoer van de server, 14 dagen | `herstart.mjs:54-64` | `scripts/ai-meting.mjs:22` |
| `logs/laatste-goed.txt` | Commit en tijd na een gezonde start, hooguit 20 regels | `uitrol.mjs:70-77` | `uitrol.mjs:80-83` |
| `logs/uitrol.log` | Eén regel per terugrol | `uitrol.mjs:152` | niet gelezen door de code |
| `logs/wachter.log`, `logs/wachter.log.1` | Tijd, code en uitkomst per gebeurtenis | `wachter.mjs:38`, `wachter.mjs:443` | niet gelezen door de code |
| `logs/wachter-meting.jsonl` | Eén meting per ronde, 14 dagen | `wachter.mjs:409`, `wachter.mjs:441` | `wachter.mjs:448` |
| `logs/wachter-stand.json` | Het probleem van nu, de nachtlijst, de mailteller, `gesloten`, `ai`, `sig`, `structureel`, `structDag` | `wachter.mjs:446` | `wachter.mjs:394`, `wachter.mjs:456` |
| `logs/wachter.pauze`, `logs/wachter.mail-uit`, `logs/wachter.sluiten-uit` | Schakelaars als bestand | de pauze met de hand; de andere twee in `wachter.mjs:462-463` | `wachter.mjs:53`, `wachter.mjs:473` |
| `backup/<JJJJ-MM-DD>/` | `dzt_uren.dump`, `fit.dump`, `verbouwing.dump`, `groei.dump`; de 14 nieuwste dagen | `backup.mjs:134-168` | `herstelproef.mjs:140-142`, `wachter.mjs:342` |
| `backup/laatste.json` | De uitkomst van de laatste poging | `backup.mjs:178-180` | `backup.mjs:63-65`, `server.mjs:688`, `server.mjs:2401` |
| `backup/factuur/` | Versleutelde factuurdumps, de 30 nieuwste | `backup.mjs:255-259` | niet gelezen door de code |
| `config.json` (niet in de repo) | Onder meer het blok `voordeur` | met de hand | `server.mjs:1710`, `server.mjs:1796` |

## Eenheden en vaste afspraken

- Tijden in de wachter en de back-up zijn Amsterdamse tijd (`wachter.mjs:48-50`, `backup.mjs:31`); de tijd in `laatste.json` en in de logs is ISO in UTC (`backup.mjs:169`, `wachter.mjs:38`).
- Geheugen in MB, schijfruimte in GB (gedeeld door `1e9`), antwoordtijd in ms (`wachter.mjs:42`, `wachter.mjs:343`, `wachter.mjs:388`).
- De grootte van een back-up in bytes (`backup.mjs:165-166`).
- Een versleuteld bestand begint met `DZTU1`, gevolgd door zout (16), iv (12) en tag (16); de inhoud begint op byte 49 (`backup.mjs:72`, `backup.mjs:90`).
