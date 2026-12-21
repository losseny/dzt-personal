# DAT-02 Migraties toepassen

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Het systeem past elke migratie die nog niet in `schema_migratie` staat één keer toe, op volgorde, elk in een eigen transactie. Dat gebeurt bij elke start van de server, bij het inrichten, bij de Harvest-import en in scripts en toetsen.
- **Stand in v1:** aan (`db.mjs:91-128`, `server.mjs:1701-1703`).
- **Wie:** de eigenaar-rol `dzt_uren_eigenaar`: elke aanroeper opent de database met `rol: 'eigenaar'` (`server.mjs:1701`, `setup.mjs:62`, `harvest.mjs:199`, `scripts/harvest-afkoppelen.mjs:24`, `scripts/proef.mjs:45`). De app-rol kan niet in `schema_migratie` schrijven (`migraties/007-rechten-runtime-rol.sql:15`).
- **Schermen:** geen scherm. De server schrijft de namen van nieuw toegepaste migraties in zijn uitvoer (`server.mjs:1703`); het inrichten toont ze of "al bij" (`setup.mjs:65`).
- **Routes, functie of taak:** geen route. De functie `migreer(db, { tot })` (`db.mjs:91-128`). Aanroepers buiten de toetsen: de start van de server (`server.mjs:1702`), `setup.mjs:63`, `harvest.mjs:200`, `scripts/harvest-afkoppelen.mjs:26`, `scripts/proef.mjs:46`, `klantportaal/proef.mjs:65`, `webofferte/proef-upload.mjs:15`, het toetssjabloon (`toetsdb.mjs:80`).
- **Regels:**
  - De hele ronde draait op één verbinding met een advisory lock op `hashtext('schema_migratie')`; een tweede proces wacht en vindt daarna alles al toegepast (`db.mjs:89`, `db.mjs:94`). Het slot gaat aan het eind expliciet terug, ook na een fout (`db.mjs:123-127`).
  - De tabel `schema_migratie` wordt hier gemaakt als hij ontbreekt, niet in een migratie (`db.mjs:95-96`).
  - Een migratie die al is toegepast wordt overgeslagen na de controle van de hash (DAT-03) (`db.mjs:106-110`).
  - Elke nieuwe migratie: `BEGIN`, de hele SQL van het bestand, een rij in `schema_migratie` met nummer, naam en hash, `COMMIT` (`db.mjs:112-116`).
  - Mislukt een migratie, dan volgt `ROLLBACK` en een fout met de naam van het bestand; de migraties ervoor blijven toegepast en de ronde stopt (`db.mjs:117-120`). Bij de start van de server staat de aanroep zonder opvang en voor het luisteren op de poort (`server.mjs:1701-1702`, `server.mjs:1792`).
  - `tot` beperkt de ronde tot en met een nummer, volgens het commentaar voor de toets "vorige versie naar nieuwe" (`db.mjs:88`, `db.mjs:105`). In de `.mjs`-bestanden van de repo is geen aanroep met `tot` gevonden (zoeken op `tot:` bij `migreer`).
  - De functie geeft de namen terug van wat nieuw is toegepast (`db.mjs:116`, `db.mjs:122`).
  - Alleen in een database waarvan de naam met `toets_` begint: rijen met `toegepast_op` gelijk aan epoch (uit het sjabloon van `toetsdb.mjs`) krijgen de tijd van nu en tellen één keer als nieuw (`db.mjs:98-103`, `db.mjs:108`; `toetsdb.mjs:80-81`).
  - De start van de server en `setup.mjs` staan achter het productieslot (`server.mjs:1696`, `setup.mjs:17`); dat slot hoort bij de module uitrol-en-bewaking.
  - De eigenaar-rol heeft geen grens op de duur van een statement; de app-rol wel (`db.mjs:29-31`).
- **Gegevens:** schrijft `schema_migratie`; voert de SQL van elke migratie uit.
- **Toets:** `toets.mjs:37-70` (FUND-01): alle migraties over een database uit de eerste fase, opnieuw draaien geeft niets, een gewijzigde hash stopt. Daarnaast roepen de toetsen van modules `migreer` aan en kijken of hun eigen migratie in de uitkomst zit (bijvoorbeeld `werk/toets-storing.mjs:55`).
- **Zekerheid:** `[gecontroleerd]`. Hoe lang een start met nieuwe migraties in productie duurt is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `migreer` | `db.mjs:91` |
| het advisory lock | `db.mjs:94`, `db.mjs:125` |
| `schema_migratie` maken | `db.mjs:95` |
| de aanroep bij de start | `server.mjs:1701` |
| het sjabloon van de toetsdatabase | `toetsdb.mjs:64`, `db.mjs:98` |
