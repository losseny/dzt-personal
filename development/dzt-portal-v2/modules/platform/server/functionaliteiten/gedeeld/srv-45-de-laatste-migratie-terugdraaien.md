# SRV-45 De laatste migratie terugdraaien

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** `terugMigratie` draait de laatst toegepaste migratie terug met een teruggaand script en haalt hem uit `schema_migratie`.
- **Stand in v1:** aan als functie; aangeroepen door `uitrol.mjs` (`npm run terugmigratie`, `package.json:15`) en door toetsen.
- **Wie:** wie het script op de server draait; geen route.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `terugMigratie(db, nr)` (`db.mjs:68-83`).
- **Regels:**
  - De migratie moet bestaan en er moet een bestand met dezelfde naam in `migraties/terug/` staan, anders een fout (`db.mjs:69-73`).
  - Alleen de migratie met het hoogste nummer in `schema_migratie` kan terug (`db.mjs:77-78`).
  - Het script en het verwijderen van de rij lopen in één transactie (`db.mjs:76-82`).
  - Het commentaar zegt dat elke migratie vanaf 1190 een teruggaand script heeft (`db.mjs:64`); niet nageteld `[onbekend]`.
- **Gegevens:** `schema_migratie`.
- **Toets:** meerdere moduletoetsen roepen de functie aan (onder meer `releases/toets.mjs`, `inbox/toets.mjs`, `chat/toets.mjs`; zoeken op de naam, niet gelezen).
- **Zekerheid:** `[gecontroleerd]` voor de functie.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `terugMigratie` | `db.mjs:68` |
