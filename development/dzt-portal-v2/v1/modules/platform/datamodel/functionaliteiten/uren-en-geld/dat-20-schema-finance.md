# DAT-20 Het schema finance (financieel dashboard)

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een eigen schema `finance` met zes tabellen voor het financieel dashboard van de eigenaar. Alleen de namen van de tabellen en de regels van de database zijn overgenomen.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/941-financien.sql`.
- **Regels:**
  - Het schema is voor PUBLIC dichtgezet (`migraties/941-financien.sql:7-8`).
  - De app-rol mag het schema gebruiken; op vier tabellen lezen, toevoegen en wijzigen, op `finance.begroting` ook wissen en op de twee historietabellen alleen lezen en toevoegen (`migraties/941-financien.sql:79-84`).
  - Er is geen beveiliging per rij op dit schema. Het commentaar zegt dat alleen de eigenaar erbij mag via de routes van de module (`migraties/941-financien.sql:3`).
  - Het schema gaat volgens het commentaar mee in de bedrijfsback-up (`migraties/941-financien.sql:6`).
  - De vlag `cc.financien` begint op aan (`migraties/941-financien.sql:86-87`).
- **Gegevens:** 6 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: financien, salesapp, scripts.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/941-financien.sql:1-12` en `:76-90`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `finance.instelling` | `migraties/941-financien.sql:11` | niet overgenomen (11 kolommen) | lezen, toevoegen, wijzigen |
| `finance.begroting` | `migraties/941-financien.sql:30` | niet overgenomen (5 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `finance.poort` | `migraties/941-financien.sql:40` | niet overgenomen (3 kolommen) | lezen, toevoegen, wijzigen |
| `finance.terugkerend` | `migraties/941-financien.sql:47` | niet overgenomen (3 kolommen) | lezen, toevoegen, wijzigen |
| `finance.historie_import` | `migraties/941-financien.sql:55` | niet overgenomen (6 kolommen) | lezen, toevoegen |
| `finance.historie` | `migraties/941-financien.sql:63` | niet overgenomen (8 kolommen) | lezen, toevoegen |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `941-financien.sql` | `migraties/941-financien.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
