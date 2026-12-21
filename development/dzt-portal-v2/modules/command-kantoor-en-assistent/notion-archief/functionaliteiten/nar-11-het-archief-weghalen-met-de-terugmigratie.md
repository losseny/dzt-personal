# NAR-11 Het archief weghalen met de terugmigratie

**Module:** [Notion-archief](../notion-archief.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de terugmigratie van 1211 verwijdert beide tabellen en daarmee de hele kopie uit Notion.
- **Stand in v1:** aan als bestand; alleen uit te voeren via `terugMigratie`; dat draait alleen de laatst toegepaste migratie terug
  (`db.mjs:65`, `db.mjs:77`). Op het meetpunt is 1211 niet de laatste migratie (`migraties/1650-autovacuum-drukke-tabellen.sql` bestaat).
- **Wie:** de eigenaarsrol (migraties draaien als eigenaar, `db.mjs:13`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `migraties/terug/1211-notion-archief.sql:1-3`.
- **Regels:**
  - Eerst `notion_archief_bestand`, dan `notion_archief`, beide met `IF EXISTS` (`migraties/terug/1211-notion-archief.sql:2-3`).
  - Het commentaar zegt: alleen terugdraaien zolang Notion nog open is (`migraties/terug/1211-notion-archief.sql:1`); de code controleert
    dat niet `[gecontroleerd]`.
  - De bestanden hangen aan de pagina met `ON DELETE CASCADE` (`migraties/1211-notion-archief.sql:27`).
- **Gegevens:** verwijdert `notion_archief` en `notion_archief_bestand`.
- **Toets:** `notion-archief/toets.mjs:89-94` heen, terug en weer heen, alleen als 1211 de laatste migratie is; op het meetpunt slaat
  de toets dit blok dus over (`notion-archief/toets.mjs:90`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Terugmigratie | `migraties/terug/1211-notion-archief.sql:2` |
| `terugMigratie` | `db.mjs:68` |
