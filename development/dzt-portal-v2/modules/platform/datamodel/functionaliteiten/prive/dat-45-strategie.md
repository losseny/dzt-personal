# DAT-45 Strategie

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Drie tabellen van het onderdeel Strategie. Alleen de namen van de tabellen en de regels van de database zijn overgenomen.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1297-strategie.sql`.
- **Regels:**
  - De app-rol kan `strategie_adviseur` en `strategie_document` alleen lezen; het commentaar zegt dat alleen de import als eigenaar-rol ze vult (`migraties/1297-strategie.sql:50`).
  - De app-rol kan een rij in `strategie_vraag` niet wissen (`migraties/1297-strategie.sql:52`).
- **Gegevens:** 3 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: scripts, strategie.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `strategie_adviseur` | `migraties/1297-strategie.sql:7` | niet overgenomen (8 kolommen) | lezen |
| `strategie_document` | `migraties/1297-strategie.sql:18` | niet overgenomen (5 kolommen) | lezen |
| `strategie_vraag` | `migraties/1297-strategie.sql:26` | niet overgenomen (18 kolommen) | lezen, toevoegen, wijzigen |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `1297-strategie.sql` | `migraties/1297-strategie.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
