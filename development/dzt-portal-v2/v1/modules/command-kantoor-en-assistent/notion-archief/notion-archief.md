# Module: Notion-archief

**Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).
**Stand van dit document:** concept.
**Geschreven door:** Claude (subagent), 21 december 2026.

Leeswijzer: een vindplaats is `bestand:regel` in de repo van het portaal op het meetpunt. Zonder map ervoor staat het bestand in
de hoofdmap. Elke functionaliteit heeft één regel Zekerheid; wijkt een losse bewering daarvan af, dan staat de markering erbij.

## Wat het is

Het Notion-archief zet alles wat de Notion-sleutel `notion-cc` ziet in twee tabellen van PostgreSQL: elke pagina, elke databaserij en
elke database, met de velden, de volledige inhoud (blokken met al hun kinderen, onbewerkt en als tekst), opmerkingen bij losse
pagina's en de bestanden die in Notion zelf staan (`notion-archief/archiveer.mjs:1-12`, `migraties/1211-notion-archief.sql:1-37`).
Het is een script dat de eigenaar met de hand draait op de opdrachtregel (`notion-archief/archiveer.mjs:12`,
`notion-archief/archiveer.mjs:154-167`). Er is geen scherm, geen route, geen achtergrondtaak en geen MCP-tool. Alleen de rol
`dzt_uren_eigenaar` kan het archief lezen; de app-rol `dzt_uren` niet (`migraties/1211-notion-archief.sql:39-43`). Andere modules
importeren eenmalig of herhaalbaar uit het archief (zie [koppelingen](koppelingen.md)).

## Afbakening en bestanden

Erbij: de archiefronde, de Notion-client met herhaalpogingen, het lezen van de blokkenboom, het halen van bestanden, het overslaan
van wat niet veranderde, de fouten per pagina, de twee tabellen en hun rechten, de terugmigratie en de toets.

Niet erbij (zie [koppelingen](koppelingen.md)): de omzetting van blokken naar tekst (`blokkenNaarTekst`, module `learning`), de
geheimenstore (`geheimen-en-koppelingen`), de databaseverbinding en de migratierunner (`db.mjs`, module `server`), de back-up
(`uitrol-en-bewaking`), de toetsketen en de bouwpoort (`toetsen-en-poorten`) en de imports die het archief lezen (`regels-en-ketens`,
`klanten`, `bedrijf`, `prive`, `offertes`).

| Bestand | Rol | Aantal regels |
|---|---|---|
| `notion-archief/archiveer.mjs` | De archiefronde (`archiveer`), de client (`maakClient`), de blokkenboom (`leesBoom`), de bestanden (`bestandenUit`, `haalBestand`), de titel (`titelVan`), de opmerkingen (`leesCommentaar`) en het startpunt op de opdrachtregel | 167 |
| `notion-archief/toets.mjs` | Moduletoets met een nep-Notion | 98 |
| `migraties/1211-notion-archief.sql` | De tabellen `notion_archief` en `notion_archief_bestand`, de index op `ouder_id`, het intrekken van de rechten van de app | 43 |
| `migraties/terug/1211-notion-archief.sql` | Terugmigratie: beide tabellen weg | 3 |

Routes, taken en schermen van deze module in gedeelde bestanden: geen. Zoeken op `notion_archief`, `notion-archief` en `archiveer`
in de repo levert in `server.mjs`, `app.js`, `werk/scherm.js`, `dzt-schil.js` en `toets.mjs` geen treffer voor deze module op. In
de gedeelde toetsketen staat de toets: `package.json:18` (`node notion-archief/toets.mjs`). In `bouwpoort.json:60` staat de
nulmeting van de vaste datums in de toets.

Gelezen, helemaal: `notion-archief/archiveer.mjs`, `notion-archief/toets.mjs`, `migraties/1211-notion-archief.sql`,
`migraties/terug/1211-notion-archief.sql`. Gelezen, deels: `CLAUDE.md` (2025-2044 en de treffers op 1978, 1998, 3257, 3260,
3445); `learning/kennis.mjs` (23-26, 45-70); `db.mjs` (13-31, 65-77); `backup.mjs` (28, 121-137); `bouwpoort.mjs` (1-14);
`docs/handboek/moduleoverzicht.md:90`; de regels van `bedrijf/bedrijf.mjs`, `ketens/ketens-db.mjs`, `klanten/crm-db.mjs`,
`scripts/strategie.mjs`, `strategie/kern.mjs`, `migraties/1586-productdatabase.sql` en de toetsen daarvan die `notion_archief`
noemen. Niet gelezen: de rest van die bestanden (andere modules); het plan `plannen/notion-eruit-18nov.md` (staat buiten de repo).

## Wie mag wat

| Rol of recht | Wat mag hij | Vindplaats |
|---|---|---|
| De databaserol `dzt_uren_eigenaar` | De ronde draaien (lezen en schrijven in beide tabellen); het archief lezen | `notion-archief/archiveer.mjs:157`, `db.mjs:20`, `migraties/1211-notion-archief.sql:39-43` |
| De app-rol `dzt_uren` | Niets: alle rechten op beide tabellen en op de reeks `notion_archief_bestand_id_seq` worden ingetrokken | `migraties/1211-notion-archief.sql:40-43`, `notion-archief/toets.mjs:14` |
| Wie het script start | Heeft toegang tot het geheim `postgres-eigenaar` (via `db.mjs`) en tot het geheim `notion-cc` nodig; een rol in het portaal speelt geen rol | `db.mjs:20`, `notion-archief/archiveer.mjs:160` |

Rechten uit `rol_permissie` worden niet gebruikt: het script loopt buiten de server.

## Functionaliteiten

Eén bestand per functionaliteit, in `functionaliteiten/`.

| Code | Functionaliteit | Stand in v1 | Bestand |
|---|---|---|---|
| NAR-01 | Een archiefronde draaien op de opdrachtregel | aan; met de hand, geen taak | [nar-01-een-archiefronde-draaien.md](functionaliteiten/nar-01-een-archiefronde-draaien.md) |
| NAR-02 | Alles ophalen wat de Notion-sleutel ziet | aan | [nar-02-alles-ophalen-wat-de-sleutel-ziet.md](functionaliteiten/nar-02-alles-ophalen-wat-de-sleutel-ziet.md) |
| NAR-03 | Een database archiveren | aan | [nar-03-een-database-archiveren.md](functionaliteiten/nar-03-een-database-archiveren.md) |
| NAR-04 | Een pagina of databaserij archiveren met de volledige inhoud | aan | [nar-04-een-pagina-of-databaserij-archiveren.md](functionaliteiten/nar-04-een-pagina-of-databaserij-archiveren.md) |
| NAR-05 | Opmerkingen bij losse pagina's bewaren | aan | [nar-05-opmerkingen-bij-losse-paginas.md](functionaliteiten/nar-05-opmerkingen-bij-losse-paginas.md) |
| NAR-06 | Bestanden uit Notion bewaren | aan | [nar-06-bestanden-uit-notion-bewaren.md](functionaliteiten/nar-06-bestanden-uit-notion-bewaren.md) |
| NAR-07 | Overslaan wat niet veranderde en alles opnieuw lezen | aan | [nar-07-overslaan-wat-niet-veranderde.md](functionaliteiten/nar-07-overslaan-wat-niet-veranderde.md) |
| NAR-08 | Een fout per pagina vastleggen en opnieuw proberen | aan | [nar-08-een-fout-per-pagina-vastleggen.md](functionaliteiten/nar-08-een-fout-per-pagina-vastleggen.md) |
| NAR-09 | De Notion-client met herhaalpogingen | aan | [nar-09-de-notion-client-met-herhaalpogingen.md](functionaliteiten/nar-09-de-notion-client-met-herhaalpogingen.md) |
| NAR-10 | Alleen de eigenaar leest het archief | aan | [nar-10-alleen-de-eigenaar-leest-het-archief.md](functionaliteiten/nar-10-alleen-de-eigenaar-leest-het-archief.md) |
| NAR-11 | Het archief weghalen met de terugmigratie | aan; alleen via `terugMigratie` | [nar-11-het-archief-weghalen-met-de-terugmigratie.md](functionaliteiten/nar-11-het-archief-weghalen-met-de-terugmigratie.md) |

## De andere bestanden van deze module

| Onderwerp | Bestand |
|---|---|
| Tabellen en eenheden | [gegevens.md](gegevens.md) |
| Wat de module altijd afdwingt of nooit doet | [regels-en-grenzen.md](regels-en-grenzen.md) |
| Vaste grenzen uit de code (er zijn geen flags) | [flags-en-instellingen.md](flags-en-instellingen.md) |
| Andere modules, extern en Claude | [koppelingen.md](koppelingen.md) |
| Besluiten en herkomst | [herkomst.md](herkomst.md) |
| Toetsen | [toetsen.md](toetsen.md) |
| Verschillen tussen documentatie en code | [verschillen-documentatie-en-code.md](verschillen-documentatie-en-code.md) |
| Knelpunten | [knelpunten.md](knelpunten.md) |
| Open vragen | [open-vragen.md](open-vragen.md) |

Geen bestand `achtergrondtaken.md`: de ronde is geen taak met `elke(...)` in `server.mjs`; zoeken op `archiveer` in `server.mjs` levert
niets op. Ze draait alleen met de hand (`notion-archief/archiveer.mjs:12`, `notion-archief/archiveer.mjs:154`).
Geen bestand `offline-en-toestellen.md`: er is geen scherm en niets op een toestel.
