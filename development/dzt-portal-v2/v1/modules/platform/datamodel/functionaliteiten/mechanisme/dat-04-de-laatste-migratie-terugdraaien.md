# DAT-04 De laatste migratie terugdraaien

**Module:** [Datamodel](../../datamodel.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Een beheerder op de server draait de laatst toegepaste migratie terug met het script van dezelfde naam in `migraties/terug/`. De rij gaat uit `schema_migratie`; een volgende ronde van `migreer` past de migratie opnieuw toe als het bestand er nog staat.
- **Stand in v1:** aan (`db.mjs:68-83`, `uitrol.mjs:155-170`). Op het meetpunt hebben 62 migraties een script in `migraties/terug/`, de laagste 1190 en de hoogste 1650; van de 165 migraties vanaf 1190 hebben 103 er geen (telling over de map).
- **Wie:** wie het commando op de server kan draaien; de database wordt geopend als eigenaar-rol (`uitrol.mjs:162`). Het commando staat achter het productieslot (`uitrol.mjs:156`).
- **Schermen:** geen scherm; de opdracht `npm run terugmigratie -- <nr> --ja` (`package.json:15`, `uitrol.mjs:7`).
- **Routes, functie of taak:** geen route. De functie `terugMigratie(db, nr)` (`db.mjs:68-83`) en de opdracht `terugmigratie` in `uitrol.mjs:155-170`.
- **Regels:**
  - Het nummer moet een bestaande migratie zijn (`db.mjs:69-70`) met een script in `migraties/terug/` van precies dezelfde naam; anders een fout en er gebeurt niets (`db.mjs:71-73`, `uitrol.mjs:161`).
  - Alleen de migratie met het hoogste nummer in `schema_migratie` kan terug, nooit een uit het midden (`db.mjs:77-78`).
  - Het script, het wissen van de rij en de controle draaien in één transactie; bij een fout volgt `ROLLBACK` (`db.mjs:76-82`).
  - Zonder `--ja` toont de opdracht alleen de naam van de database, de laatste migratie en wat hij zou doen (`uitrol.mjs:164-166`).
  - De code terughalen is een aparte stap; zonder die stap past de volgende start de migratie opnieuw toe (`uitrol.mjs:166`). Andersom laat `terugrollen` van de code de database ongemoeid en noemt het de migraties die blijven staan (`uitrol.mjs:93`, `uitrol.mjs:150`).
  - Een script kan bewust niets doen: `migraties/terug/1560-techlead-rechten.sql:1-3` voert alleen `SELECT 1` uit omdat de rechten al in productie stonden.
  - Een script kan weigeren: `migraties/terug/1190-mcp-limieten.sql:2-5` zet een grens terug en stopt als bestaande gegevens daar niet aan voldoen.
- **Gegevens:** schrijft `schema_migratie` (wissen van één rij); voert de SQL van het script uit.
- **Toets:** drie toetsen draaien "heen, terug en weer heen", elk alleen als hun migratie de laatste is: `klanten/toets-crm.mjs:132-136` (1216), `ketens/toets-db.mjs:89-93` (1217), `mail/toets-todo-db.mjs:100-103` (1210). Op het meetpunt is 1650 de laatste. Voor de opdracht in `uitrol.mjs` is in `uitrol-toets.mjs` geen toets gevonden (zoeken op `terugmigratie`).
- **Zekerheid:** `[gecontroleerd]`. Of er in productie ooit een migratie is teruggedraaid is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `terugMigratie` | `db.mjs:68` |
| de opdracht `terugmigratie` | `uitrol.mjs:155` |
| de map met scripts | `migraties/terug/` (62 bestanden) |
| per migratie of er een script is | [migraties per nummerblok](../../migraties-per-nummerblok/migraties-per-nummerblok.md), kolom Terug |
