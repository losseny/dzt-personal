# Toetsen en poorten: gegevens

**Module:** [Toetsen en poorten](toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

De module heeft geen eigen tabellen in de database van het portaal en geen migratie. Wat ze leest en schrijft:

| Tabel of bestand | Wat erin staat | Gemaakt in | Gelezen of geschreven door |
|---|---|---|---|
| `schema_migratie` | Per toegepaste migratie het nummer, de naam, de hash en `toegepast_op` | Geen migratie: `migreer` maakt de tabel aan (`db.mjs:95-96`, module server) | `toetsdb.mjs:81` zet in het sjabloon `toegepast_op = 'epoch'`; `db.mjs:100-103` zet dat in een kopie terug |
| `pg_database` (catalogus van PostgreSQL) | De databases in het toetscluster | PostgreSQL | gelezen in `toetsdb.mjs:69-70`, `toetsdb.mjs:106`, `toetsdb.mjs:110` |
| Databases `toets_<ms>_<rand>` | Een toetsdatabase per run | `toetsdb.mjs:98`, `toetsdb.mjs:116` | de toets die hem vroeg |
| Databases `sjabloon_<sleutel>_<ms>` en `sjabloon_bouw_<pid>_<ms>` | Het gemigreerde sjabloon en het sjabloon in aanbouw | `toetsdb.mjs:74-85` | `toetsdb.mjs:116` (als `TEMPLATE`) |
| `bouwpoort.json` | `terug_vanaf` (een nummer) en `datums` (per toetsbestand een aantal) | in de repo | gelezen in `bouwpoort.mjs:64`; geschreven in `bouwpoort.mjs:72` |
| `sql-poort.json` | Per bestand per uitdrukking een aantal | in de repo | gelezen in `sql-poort.mjs:119`; geschreven in `sql-poort.mjs:116` |
| `logs/toets-tijden.jsonl` | Per gedraaide stap één regel JSON: `run`, `commit`, `schoon`, `i`, `cmd`, `ms`, `ok` | `toets-keten.mjs:41`, `toets-keten.mjs:48`; buiten git (`.gitignore:9`) | `toets-keten.mjs:34` (`--hervat`) |
| De map van het toetsslot met het bestand `pid` | Het proces-id van de keten die draait | `toets-slot.mjs:14` | `toets-slot.mjs:18`, `toets-slot.mjs:39` |
| De clustermap met `data`, `slot` en `log.txt` | Het toetscluster op schijf | `toetsdb.mjs:40-56` | PostgreSQL |
| `.nvmrc` | De versie van Node | in de repo (module server) | `toets-keten.mjs:19` |
| `package.json` | De stappen van de keten | in de repo (module server) | `toets-keten.mjs:11-12` |

De hoofdtoets `toets.mjs` gebruikt in zijn toetsdatabase de tabellen van veel modules (bijvoorbeeld `gebruiker`, `klant`, `project`, `uur`, `deal`, `offerte` in `toets.mjs:45-50`). Die tabellen horen bij die modules en staan daar in `gegevens.md`.

## Eenheden en vaste afspraken

- Tijd in het tijdenlog is in milliseconden (`ms`, `toets-keten.mjs:46-48`); `run` is een tijdstip in ISO-vorm in UTC (`toets-keten.mjs:26`).
- De naam van een toetsdatabase bevat het tijdstip van aanmaken in milliseconden; het opruimen rekent daarmee (`toetsdb.mjs:98`, `toetsdb.mjs:107`).
- De dag in de sleutel van het sjabloon en in de waarschuwing van de bouwpoort is de datum in `Europe/Amsterdam` (`toetsdb.mjs:67`, `bouwpoort.mjs:81`).
- Een vaste datum in een toets heeft de vorm `JJJJ-MM-DD` met het jaar in de eenentwintigste eeuw (`bouwpoort.mjs:16`).
- Het nummer van een migratie is het getal van drie of vier cijfers aan het begin van de bestandsnaam (`bouwpoort.mjs:15`, `bouwpoort.mjs:23`).
