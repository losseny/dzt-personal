# BNK-08 Categorieën lezen

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van actieve categorieën voor uitgaven, op naam.
- **Stand in v1:** aan (`bank.mjs:289-292`).
- **Wie:** `geld.lezen` (`bank.mjs:290`).
- **Schermen:** Analyse, keuzelijst bij Nog in te delen (`sales/schermen.js:1001`, `sales/schermen.js:1236`). Het scherm AMEX krijgt de categorieën via `GET /api/amexmaand` (`amex/amex.mjs:377`).
- **Routes, functie of taak:** `GET /api/geldcategorieen` (`bank.mjs:289`).
- **Regels:** alleen `actief` (`bank.mjs:291`). De beginlijst van elf categorieën staat in de migratie (`migraties/022-geld-categorieen.sql:9-10`). Een route om categorieën toe te voegen of te wijzigen is in de bronnen van deze module niet gevonden.
- **Gegevens:** leest `geld_categorie`.
- **Toets:** `toets.mjs:802`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/geldcategorieen'` | `bank.mjs:289` |
| beginlijst | `migraties/022-geld-categorieen.sql:9` |
