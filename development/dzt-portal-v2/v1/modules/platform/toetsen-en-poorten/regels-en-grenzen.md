# Toetsen en poorten: regels en harde grenzen

**Module:** [Toetsen en poorten](toetsen-en-poorten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

Wat de module altijd afdwingt of nooit doet, los van één functionaliteit.

- **Nooit de database van productie.** Een toetsdatabase staat in een eigen cluster op een eigen poort, alleen op `127.0.0.1` (`toetsdb.mjs:26`, `toetsdb.mjs:56`). De verbindingsteksten die `toetsDatabase` teruggeeft wijzen altijd naar dat cluster (`toetsdb.mjs:126`). De aanroeper moet ze zelf in `UREN_PG` en `UREN_PG_EIGENAAR` zetten (`toets.mjs:17-18`); `toetsdb.mjs` doet dat niet.
- **De rollen van productie.** Elke toetsdatabase heeft de rollen `dzt_uren_eigenaar` en `dzt_uren`, zonder superuser (`toetsdb.mjs:102-104`).
- **Een toets merkt het sjabloon niet.** In een kopie geeft de eerste `migreer` dezelfde lijst terug als op een lege database (`db.mjs:98-103`, `db.mjs:108`). Dat geldt alleen in een database waarvan de naam met `toets_` begint (`db.mjs:101`).
- **Per dag een nieuw sjabloon.** De datum zit in de sleutel, zodat een migratie die de datum van vandaag gebruikt hetzelfde geeft als zonder sjabloon (`toetsdb.mjs:66-68`).
- **Eén tegelijk, op vier plekken.** De volle keten per computer (`toets-slot.mjs:13-26`); het aanmaken van het cluster (`toetsdb.mjs:41-51`); het bouwen van het sjabloon (`toetsdb.mjs:73`); het terugzetten naar fase 1 in de hoofdtoets (`toets.mjs:41-42`).
- **Opruimen ook na een fout.** De toetsdatabase gaat weg bij het einde van het proces en bij een signaal (`toetsdb.mjs:124-125`); wat blijft liggen gaat weg na 3 uur bij een volgende run (`toetsdb.mjs:105-108`). Het toetsslot gaat terug bij het einde en bij een signaal (`toets-slot.mjs:40-41`).
- **Rood stopt.** De keten stopt bij de eerste rode stap (`toets-keten.mjs:49-52`). De poorten stoppen met exitcode 1 (`bouwpoort.mjs:85`, `sql-poort.mjs:127`).
- **Groen is een letterlijke regel.** Alleen een run zonder `--vanaf` en `--alleen` kan een vinkje (teken U+2713) en dan `keten groen` zeggen (`toets-keten.mjs:55-57`).
- **Poorten lezen, ze voeren niets uit.** De bouwpoort en de SQL-poort lezen bestanden en de uitvoer van `git ls-files`; ze maken geen verbinding met een database (`bouwpoort.mjs:10-12`, `sql-poort.mjs:10-12`).
- **Poorten zijn een ratel.** Beide vergelijken een telling met een nulmeting in een JSON-bestand; meer dan de nulmeting is rood, minder niet (`bouwpoort.mjs:77-78`, `sql-poort.mjs:122`). De nulmeting gaat niet vanzelf omlaag.
- **Nieuwe bestanden tellen mee.** Beide poorten nemen ook bestanden die nog niet zijn gecommit (`--others`) en slaan over wat `.gitignore` uitsluit (`--exclude-standard`) (`bouwpoort.mjs:67`, `sql-poort.mjs:85-86`).
- **Toetsbestanden vallen buiten de SQL-poort.** Elk pad met `toets` erin wordt niet gekeurd op SQL (`sql-poort.mjs:87`).
- **Geen AI.** De runner en de poorten noemen zichzelf een regel zonder model (`toets-keten.mjs:2`, `bouwpoort.mjs:1`, `sql-poort.mjs:2`); in de gelezen bestanden staat geen aanroep van een model.
- **Audit.** De module schrijft geen audit-acties. Wat er gedraaid is, staat alleen in `logs/toets-tijden.jsonl` (`toets-keten.mjs:48`).
- **Privacy.** De hoofdtoets gebruikt nagebootste bronnen in plaats van Notion, Drive, Harvest, Gmail en Google (`toets.mjs:2-3`, `toets.mjs:165-202`). In het bestand staan wel e-mailadressen en namen als proefgegevens (`toets.mjs:45`, `toets.mjs:99-100`, `toets.mjs:215`, namen niet overgenomen).
