# DAT-17 Verlof, payroll en HR

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De tabellen van verlof, van het maandvoorstel voor de salarisadministratie en van HR. Van HR en payroll zijn alleen de namen van de tabellen en de regels van de database overgenomen.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/1171-payroll.sql`, `migraties/1172-payroll-overzicht.sql`, `migraties/1323-hr.sql`, `migraties/1550-verlof.sql`. Later gewijzigd met ALTER TABLE in `migraties/1176-payroll-pdf.sql:4`, `migraties/1333-hr-plus-min.sql:6`, `migraties/1541-payroll-gmail.sql:6` (per bestand de eerste regel).
- **Regels:**
  - De app-rol kan een rij in `verlof` niet wissen; het commentaar noemt de standen ingetrokken en afgewezen als vervanging (`migraties/1550-verlof.sql:60`).
  - De app-rol kan in `hr_medewerker` en `hr_item` niet wissen (`migraties/1323-hr.sql:49`).
- **Gegevens:** 5 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: hr, payroll, scripts, urenapp, verlof.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `verlof` | `migraties/1550-verlof.sql:18` | `id`, `gebruiker_id`, `soort`, `van`, `tot`, `deel`, `dag_min`, `duur_min`, `van_saldo`, `notitie`, `status`, `beslist_op`, `gemaakt`, `gewijzigd`, `row_version` | lezen, toevoegen, wijzigen |
| `payroll_maand` | `migraties/1171-payroll.sql:2` | niet overgenomen (3 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `payroll_overzicht` | `migraties/1172-payroll-overzicht.sql:4` | niet overgenomen (6 kolommen) | alles (lezen, toevoegen, wijzigen, wissen) |
| `hr_medewerker` | `migraties/1323-hr.sql:7` | niet overgenomen (13 kolommen) | lezen, toevoegen, wijzigen |
| `hr_item` | `migraties/1323-hr.sql:25` | niet overgenomen (17 kolommen) | lezen, toevoegen, wijzigen |

## Unieke indexen

| Index | Op tabel | Vindplaats |
|---|---|---|
| `verlof_overwerk_week` | `verlof` | `migraties/1550-verlof.sql:41` |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `1171-payroll.sql` | `migraties/1171-payroll.sql:1` |
| migratie `1172-payroll-overzicht.sql` | `migraties/1172-payroll-overzicht.sql:1` |
| migratie `1323-hr.sql` | `migraties/1323-hr.sql:1` |
| migratie `1550-verlof.sql` | `migraties/1550-verlof.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
