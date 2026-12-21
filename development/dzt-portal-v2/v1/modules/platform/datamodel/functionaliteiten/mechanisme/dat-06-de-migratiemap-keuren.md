# DAT-06 De migratiemap keuren voor de toetsen

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een vaste controle keurt de map `migraties/` voordat de toetsen draaien: de naam van elk bestand, elk nummer één keer, elk terugscript bij een bestaande migratie en boven een grensnummer een terugscript of een reden waarom niet. Het bestand `bouwpoort.mjs` hoort bij de module toetsen-en-poorten; hier staat alleen het deel over migraties.
- **Stand in v1:** aan, als eerste stap van `toets:bouw` (`package.json:17`, `toets-keten.mjs:12`). De grens `terug_vanaf` staat op 1659 (`bouwpoort.json:2`); het hoogste nummer op het meetpunt is 1650, dus de regel over het terugscript raakt nog geen bestaande migratie.
- **Wie:** wie de toetsketen draait.
- **Schermen:** geen scherm; uitvoer "bouwpoort groen" of een lijst fouten (`bouwpoort.mjs:85-86`).
- **Routes, functie of taak:** geen route. `keurMigraties({ bestanden, terug, inhoud, vanaf })` (`bouwpoort.mjs:19-34`) en de aanroep als script (`bouwpoort.mjs:60-65`).
- **Regels:**
  - Elke naam in `migraties/` moet passen op hetzelfde patroon als in `db.mjs`; anders een fout, omdat `db.mjs` zo'n bestand zonder melding overslaat (`bouwpoort.mjs:15`, `bouwpoort.mjs:22`).
  - Een nummer mag één keer voorkomen (`bouwpoort.mjs:23-25`).
  - Elk bestand in `migraties/terug/` moet een migratie met precies die naam hebben (`bouwpoort.mjs:27`).
  - Een migratie met een nummer boven `vanaf` heeft een bestand in `migraties/terug/` of een regel `-- geen-terug: <reden>` (`bouwpoort.mjs:28-31`). In de migraties op het meetpunt komt `geen-terug` niet voor (zoeken in `migraties/*.sql`).
  - De controle kijkt niet naar de inhoud van een terugscript.
  - Bij het laden toetst het bestand zijn eigen regels met een vaste lijst namen (`bouwpoort.mjs:49-54`).
- **Gegevens:** leest `migraties/`, `migraties/terug/` en `bouwpoort.json`; geen tabel.
- **Toets:** de zelftoets in `bouwpoort.mjs:49-57`.
- **Zekerheid:** `[gecontroleerd]` voor het deel over migraties. De regels over vaste datums in toetsen (`bouwpoort.mjs:36-46`, `bouwpoort.mjs:67-84`) zijn gelezen maar horen niet bij deze module.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `keurMigraties`, `NAAM` | `bouwpoort.mjs:19`, `bouwpoort.mjs:15` |
| de grens `terug_vanaf` | `bouwpoort.json:2` |
| de plek in de keten | `package.json:17` |
