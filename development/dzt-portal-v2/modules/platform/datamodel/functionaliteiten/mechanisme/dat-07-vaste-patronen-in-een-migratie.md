# DAT-07 Vaste patronen in een migratie

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Wat een migratiebestand naast tabellen maakt of doet en in welke vaste vorm: rechten voor de app-rol onder een voorwaarde, vulgegevens voor vlaggen en rechten, het omzetten van bestaande gegevens, eigen schema's, functies, triggers en indexen. De aantallen hieronder zijn tellingen over `migraties/*.sql` op het meetpunt (zoeken op het genoemde patroon, zonder `migraties/terug/`).
- **Stand in v1:** aan; elk bestand draait één keer in één transactie (DAT-02).
- **Wie:** de eigenaar-rol `dzt_uren_eigenaar` (DAT-05).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route; de bestanden in `migraties/`.
- **Regels:**
  - Rechten onder een voorwaarde: 157 bestanden bevatten een blok dat eerst kijkt of de rol `dzt_uren` bestaat (`pg_roles WHERE rolname = 'dzt_uren'`); in 151 daarvan staat ook `current_user <> 'dzt_uren'`. Voorbeeld: `migraties/1190-mcp-limieten.sql:20-23`. Zonder die rol in het cluster krijgt de app-rol dus geen van die rechten.
  - Een blok begint vaak met `REVOKE ALL` op de nieuwe tabel en deelt daarna alleen uit wat nodig is (`migraties/1190-mcp-limieten.sql:21-22`).
  - Vlaggen: 103 bestanden zetten rijen in `feature_flag` (voorbeeld `migraties/941-financien.sql:86-87`). De sleutels en beginwaarden staan in [inventaris/vlaggen.md](../../../../../inventaris/vlaggen.md).
  - Rechten per rol: 22 bestanden zetten rijen in `rol_permissie`. `migraties/1560-techlead-rechten.sql:1-6` legt achteraf vast wat op 19 december 2026 rechtstreeks in productie was gezet, met `ON CONFLICT DO NOTHING` (`migraties/1560-techlead-rechten.sql:7-31`).
  - Vulgegevens herhaalbaar: 121 bestanden gebruiken `ON CONFLICT`; 34 gebruiken `IF NOT EXISTS`. Migratie 001 is zo geschreven dat hij over een bestaand schema heen kan (`migraties/001-basis.sql:1-2`).
  - Bestaande gegevens omzetten: 41 bestanden hebben een `UPDATE` aan het begin van een regel. `migraties/002-geld-en-minuten.sql:5-9` zet uren om naar minuten en zet daarvoor `app.import` aan voor de transactie (`migraties/002-geld-en-minuten.sql:3`).
  - Weghalen komt weinig voor: één `DROP TABLE` als opdracht, op een tijdelijke tabel die dezelfde migratie maakte (`migraties/1586-productdatabase.sql:97`, `migraties/1586-productdatabase.sql:148`); de andere drie vindplaatsen van die woorden staan in commentaar (`migraties/1189-klantportaal.sql:6`, `migraties/1336-troubleshoot.sql:4`, `migraties/1344-vraagdzt.sql:11`). `DROP COLUMN` staat als opdracht alleen in `migraties/002-geld-en-minuten.sql:9`, `:13` en `:21`; in `migraties/1344-vraagdzt.sql:11-12` staat het in commentaar.
  - Eigen schema's: vijf (`migraties/502-fit.sql:8`, `migraties/602-verbouwing.sql:9`, `migraties/605-groei.sql:9`, `migraties/941-financien.sql:7`, `migraties/961-learning.sql:14`). Eén extensie: `unaccent` (`migraties/1060-zoeken-accenten.sql:5`).
  - Beveiliging per rij staat in 15 bestanden; zie [beveiliging per rij](../../regels-en-grenzen/beveiliging-per-rij.md). Functies en triggers: zie [functies in de database](../../regels-en-grenzen/functies-in-de-database.md) en [triggers](../../regels-en-grenzen/triggers.md). Een functie wordt in een latere migratie vervangen met `CREATE OR REPLACE`; de laatste definitie geldt (voorbeeld `uur_slot`: `migraties/001-basis.sql:78-84` en `migraties/007-rechten-runtime-rol.sql:21-27`).
  - Indexen: 164 bestanden maken een index; geen enkele met `CONCURRENTLY` (elke migratie draait in een transactie, `db.mjs:112-115`).
  - Instellingen per tabel: `migraties/1650-autovacuum-drukke-tabellen.sql:6-14` zet autovacuum per tabel voor negen tabellen.
  - Het commentaar bovenaan een migratie draagt de herkomst: datum, plan en vaak een citaat (voorbeeld `migraties/1190-mcp-limieten.sql:1-4`). In 16 bestanden verwijst het naar het eigen terugscript.
  - Eén migratie schrijft zelf in `audit_event` (`migraties/008-rollen-uit-harvest.sql:11-12`).
- **Gegevens:** alle tabellen; per groep in DAT-08 tot en met DAT-45.
- **Toets:** `toets.mjs:59-65` (alle migraties over een oude database, met de omzetting naar minuten en centen).
- **Zekerheid:** `[gecontroleerd]` voor de genoemde vindplaatsen. De aantallen komen uit zoeken op tekst; een patroon dat anders is geschreven telt niet mee. Helemaal gelezen: 001 (regels 1-90), 002 (regels 1-21), 007, 1190, 1560, 1650 en hun terugscripts; de rest alleen via de tellingen en de regels die de groepsbestanden noemen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het blok met rechten onder voorwaarde (eerste keer) | `migraties/007-rechten-runtime-rol.sql:4` |
| omzetten van bestaande gegevens | `migraties/002-geld-en-minuten.sql:3` |
| rechten uit productie vastgelegd | `migraties/1560-techlead-rechten.sql:1` |
| per migratie wat hij maakt | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
