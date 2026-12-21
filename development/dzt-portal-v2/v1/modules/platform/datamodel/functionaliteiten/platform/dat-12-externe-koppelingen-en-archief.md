# DAT-12 Externe koppelingen en het Notion-archief

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** De koppeltabellen tussen een object in een externe bron en een klant of project in het portaal en het archief van Notion.
- **Stand in v1:** aan. De tabellen ontstaan doordat de server bij elke start alle migraties toepast (`server.mjs:1701-1703`). Of een tabel in productie gevuld is, is `[onbekend]`.
- **Wie:** de app-rol `dzt_uren` binnen de rechten in de tabel hieronder; de eigenaar-rol `dzt_uren_eigenaar` (migraties en scripts) mag alles wat een trigger niet weigert. Wie in het portaal bij deze gegevens mag, staat bij de modules die de tabellen gebruiken.
- **Schermen:** geen scherm (alleen de database).
- **Routes, functie of taak:** geen route. Gemaakt in `migraties/006-koppelingen-en-flags.sql`, `migraties/1211-notion-archief.sql`.
- **Regels:**
  - Eén extern object hoort bij één intern object en per bron heeft een intern object hooguit één extern object (`migraties/006-koppelingen-en-flags.sql:23-24`).
  - Het interne type is `klant` of `project`; de methode is `exacte_naam` of `handmatig` (`migraties/006-koppelingen-en-flags.sql:18-20`).
  - De app-rol heeft geen enkel recht op `notion_archief` en `notion_archief_bestand` en ook niet op de reeks van de tweede tabel (`migraties/1211-notion-archief.sql:40-42`). Alleen de eigenaar-rol leest en schrijft ze.
- **Gegevens:** 4 tabellen; zie de tabel hieronder. Gebruikt volgens de inventaris door: (root), bedrijf, dag, kantoor, ketens, klanten, mail, notion-archief, rinkel, salesdb, scripts, werk.
- **Toets:** `toets.mjs:37-70` past alle migraties toe op een database uit de eerste fase. De regels van deze groep worden verder getoetst in de toetsen van de modules die de tabellen gebruiken; die zijn hier niet gelezen.
- **Zekerheid:** `[gecontroleerd]`. Gelezen: `migraties/006-koppelingen-en-flags.sql` (helemaal); `migraties/1211-notion-archief.sql:40-42`. De overige migraties van deze groep zijn alleen op de genoemde regels gelezen; tabellen, kolommen, rechten, triggers en unieke indexen komen uit een telling over alle migraties.

## Tabellen

De kolommen zijn die uit de `CREATE TABLE`; kolommen uit een latere `ALTER TABLE` staan in de migraties bij Routes, functie of taak. De rechten zijn die van de app-rol `dzt_uren` na alle migraties ([hoe afgeleid](../../regels-en-grenzen/rechten-van-de-app-rol.md)).

| Tabel | Gemaakt in | Kolommen bij het maken | Rechten van `dzt_uren` |
|---|---|---|---|
| `externe_ref` | `migraties/006-koppelingen-en-flags.sql:13` | `bron`, `scope`, `type`, `extern_id`, `intern_type`, `intern_id`, `methode`, `gekoppeld_door`, `gekoppeld_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `externe_bron` | `migraties/006-koppelingen-en-flags.sql:28` | `bron`, `scope`, `type`, `extern_id`, `titel`, `gelezen_op` | alles (lezen, toevoegen, wijzigen, wissen) |
| `notion_archief` | `migraties/1211-notion-archief.sql:6` | `id`, `soort`, `ouder_soort`, `ouder_id`, `titel`, `props`, `schema`, `blokken`, `tekst`, `commentaar`, `url`, `gemaakt`, `bewerkt`, `gelezen_op`, `fout` | geen |
| `notion_archief_bestand` | `migraties/1211-notion-archief.sql:25` | `id`, `archief_id`, `waar`, `naam`, `link`, `mime`, `bytes`, `grootte`, `fout`, `gelezen_op` | geen |

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| migratie `006-koppelingen-en-flags.sql` | `migraties/006-koppelingen-en-flags.sql:1` |
| migratie `1211-notion-archief.sql` | `migraties/1211-notion-archief.sql:1` |
| de migraties per nummer | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md) |
