# DAT-14 Beveiliging: de securitybot

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De tabellen van de securitybot: adviezen, treffers, de stand van het lezen, de mails en de software per projectdocument.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1435-securitybot.sql`, `migraties/1445-securitybot-melding.sql`, `migraties/1485-securitybot-teammail.sql`.
- **Regels:** alleen wat de tabellen hieronder tonen (rechten, triggers, unieke indexen); de migraties van deze groep zijn niet verder gelezen.
- **Gegevens:** 6 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: beveiliging, licentie, mail.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `advisory` | `migraties/1435-securitybot.sql:8` | `id`, `sleutel`, `bron`, `fabrikant`, `titel`, `omschrijving`, `producten`, `ernst`, `score`, `misbruikt`, `link`, `samenvatting`, `gepubliceerd`, `bijgewerkt`, `gezien` | alles (lezen, toevoegen, wijzigen, wissen) |
| `advisory_treffer` | `migraties/1435-securitybot.sql:29` | `id`, `advisory_id`, `klant_id`, `project_id`, `apparaten`, `zekerheid`, `contract`, `stand`, `werkitem_id`, `offerte_id`, `gemaakt`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |
| `beveiliging_cursor` | `migraties/1435-securitybot.sql:59` | `bron`, `stand`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `beveiliging_dagmail` | `migraties/1445-securitybot-melding.sql:12` | `dag`, `stand`, `n`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `beveiliging_teammail` | `migraties/1485-securitybot-teammail.sql:9` | `advisory_id`, `stand`, `n_aan`, `n_klanten`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `projectdoc_software` | `migraties/1435-securitybot.sql:48` | `projectdoc_id`, `product`, `versie`, `bron`, `gewijzigd_door`, `gewijzigd` | alles (lezen, toevoegen, wijzigen, wissen) |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `1435-securitybot.sql` | `migraties/1435-securitybot.sql:1` |
| migratie `1445-securitybot-melding.sql` | `migraties/1445-securitybot-melding.sql:1` |
| migratie `1485-securitybot-teammail.sql` | `migraties/1485-securitybot-teammail.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
