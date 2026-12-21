# DAT-01 Migratiebestanden lezen en ordenen

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Het systeem leest de map `migraties/`, kiest de bestanden met een geldige naam, zet ze op volgorde van nummer en rekent per bestand een hash uit. Die lijst is de invoer voor het toepassen (DAT-02), het terugdraaien (DAT-04), het toetssjabloon en de herstelproef.
- **Stand in v1:** aan (`db.mjs:43-49`). Op het meetpunt staan er 407 bestanden in `migraties/` (nummers 1 tot en met 1650) en 62 in `migraties/terug/`, samen 469 (telling over de map).
- **Wie:** geen rol; de functie leest alleen bestanden van de schijf.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** geen route. De functie `migraties()` (`db.mjs:43-49`), met de map in `MAP` (`db.mjs:40`).
- **Regels:**
  - Een bestand telt mee als de naam past op `^\d{3,4}-[a-z0-9-]+\.sql$`: drie of vier cijfers, een streepje, kleine letters, cijfers en streepjes (`db.mjs:45`). Een bestand met een andere naam wordt zonder melding overgeslagen; de submap `terug` valt daardoor ook af (`db.mjs:45`; `bouwpoort.mjs:2`, `bouwpoort.mjs:22`).
  - Vier cijfers mag vanaf 1000; 999 was het laatste nummer van drie cijfers (`db.mjs:44`).
  - De volgorde is die van het nummer als getal, niet als tekst (`db.mjs:44-45`).
  - Per bestand komt terug: `nr`, `naam`, `sql` en `hash`; de hash is de sha256 van de tekst van het bestand (`db.mjs:46-47`).
  - De functie zelf weigert geen dubbel nummer; dat doet de bouwpoort (DAT-06) en anders de primaire sleutel van `schema_migratie` bij het toepassen (`db.mjs:95-96`, `db.mjs:114`; `bouwpoort.mjs:2-3`).
  - De nummers lopen niet door. Bouwers spraken blokken af, vastgelegd in commentaar van migraties: mail vanaf 101 (`CLAUDE.md:430` `[alleen documentatie]`), Kantoor 201+, ketens 301+, login 401+ en meldingen 501+ (`migraties/501-meldingen.sql:1-2`, `migraties/401-google-login.sql:2`), locatie 701+ (`migraties/701-locatie-aanwezig.sql:1`), Exact 801+ (`migraties/801-exact.sql:1`), 9xx, 95x, 96x, 971+ en 98x (`migraties/901-denktank.sql:1`, `migraties/951-scherm.sql:1`, `migraties/961-learning.sql:1`, `migraties/971-idee.sql:1`, `migraties/981-productmedia.sql:1`). De code dwingt geen blok af. Hoeveel migraties per honderdtal: zie [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md).
- **Gegevens:** leest de bestanden in `migraties/`; geen tabel.
- **Toets:** `toets.mjs:59` vergelijkt wat `migreer` teruggeeft met de namen uit `migraties()`. De sortering op getal heeft geen eigen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`. Of een blok uit het commentaar nog wordt aangehouden is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `migraties`, `MAP` | `db.mjs:43`, `db.mjs:40` |
| het patroon van de naam, ook in de bouwpoort (`NAAM`) | `db.mjs:45`, `bouwpoort.mjs:15` |
| gebruikers van de lijst | `db.mjs:69`, `db.mjs:105`, `toetsdb.mjs:68`, `herstelproef.mjs:59`, `uitrol.mjs:160` |
