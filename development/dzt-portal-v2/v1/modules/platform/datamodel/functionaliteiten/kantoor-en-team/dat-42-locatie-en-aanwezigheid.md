# DAT-42 Locatie en aanwezigheid

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Het beleid en de toestellen van de locatiemodule, wie aanwezig is, wat iemand zelf aangeeft en de stand en bronnen van Wie is waar.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/701-locatie-aanwezig.sql`, `migraties/1327-aanwezig-zelf.sql`, `migraties/1480-wie-is-waar.sql`. Later gewijzigd met ALTER TABLE in `migraties/1475-kantoor-herinnering.sql:7` (per bestand de eerste regel).
- **Regels:**
  - De app-rol kan `locatie_beleid` en `locatie_toestel` alleen lezen (`migraties/701-locatie-aanwezig.sql:23-24`).
- **Gegevens:** 6 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: kantoorscherm, locatie, scripts, wieiswaar.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor de vindplaatsen: tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties en de genoemde regels zijn gelezen. De migraties van deze groep zijn niet helemaal gelezen; wat een kolom betekent is `[onbekend]`.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `locatie_beleid` | `migraties/701-locatie-aanwezig.sql:2` | `sleutel`, `stand` | lezen |
| `locatie_toestel` | `migraties/701-locatie-aanwezig.sql:8` | `id`, `label`, `hash`, `actief` | lezen |
| `locatie_aanwezig` | `migraties/701-locatie-aanwezig.sql:16` | `id`, `stand`, `sinds`, `uit_op`, `gezien_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `aanwezig_zelf` | `migraties/1327-aanwezig-zelf.sql:5` | `gebruiker_id`, `dag`, `stand`, `op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `wieiswaar_stand` | `migraties/1480-wie-is-waar.sql:8` | `gebruiker_id`, `kantoor`, `vpn` | alles (lezen, toevoegen, wijzigen, wissen) |
| `wieiswaar_bron` | `migraties/1480-wie-is-waar.sql:14` | `id`, `label`, `hash`, `actief` | alles (lezen, toevoegen, wijzigen, wissen) |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `701-locatie-aanwezig.sql` | `migraties/701-locatie-aanwezig.sql:1` |
| migratie `1327-aanwezig-zelf.sql` | `migraties/1327-aanwezig-zelf.sql:1` |
| migratie `1480-wie-is-waar.sql` | `migraties/1480-wie-is-waar.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
