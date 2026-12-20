# SRV-44 Migraties toepassen

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `migreer` past de genummerde SQL-bestanden uit `migraties/` één keer toe, elk in een eigen transactie. De functie houdt bij welke er zijn toegepast. Dit is het mechanisme; de inhoud van de migraties hoort bij module datamodel.
- **Stand in v1:** aan; loopt bij elke start van de server (`server.mjs:1701-1703`).
- **Wie:** het proces, met de rol `eigenaar`.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `migraties()` (`db.mjs:43-49`), `migreer(db, { tot })` (`db.mjs:91-128`).
- **Regels:**
  - Een migratie is een bestand `NNN-omschrijving.sql` met drie of vier cijfers, kleine letters, cijfers en streepjes; gesorteerd op het getal (`db.mjs:44-45`).
  - Per bestand een sha256 van de inhoud (`db.mjs:47`).
  - De hele ronde draait op één verbinding onder een advisory lock op `schema_migratie`; het slot wordt aan het eind expliciet teruggegeven (`db.mjs:94`, `db.mjs:124-126`).
  - De tabel `schema_migratie` wordt gemaakt als hij er niet is: `nr`, `naam`, `hash`, `toegepast_op` (`db.mjs:95-96`).
  - Is een toegepaste migratie op schijf veranderd (andere hash), dan stopt `migreer` met een fout (`db.mjs:107`).
  - Mislukt een migratie, dan wordt die teruggedraaid en stopt de ronde met de naam van het bestand in de fout (`db.mjs:111-120`).
  - `tot` beperkt de ronde tot en met een nummer (`db.mjs:105`).
  - In een database waarvan de naam met `toets_` begint, tellen rijen met `toegepast_op = 'epoch'` één keer als nieuw (`db.mjs:98-103`, `db.mjs:108`).
  - Geeft de namen van de nieuw toegepaste migraties terug (`db.mjs:122`).
- **Gegevens:** schrijft en leest `schema_migratie`; voert de SQL van elke migratie uit.
- **Toets:** `toets.mjs:37-68` (vanaf een database uit fase 1, opnieuw draaien geeft niets, een gewijzigde migratie stopt de start).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `migraties` | `db.mjs:43` |
| `migreer` | `db.mjs:91` |
