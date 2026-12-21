# OFF-24 Een offerte verwijderen

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een offerte met zijn PDF en vaste versies helemaal weghalen, zolang er geen akkoord, project of factuur aan hangt. Bij een import
  heet de knop Verwijder import (OFF-28). Er gaat niets naar de klant; een concept in Gmail haalt de gebruiker zelf weg.
- **Stand in v1:** aan (`sales.mjs:858-867`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:859`).
- **Schermen:** knop Verwijder offerte onderaan het detail, of de reden waarom het niet kan (`sales/schermen.js:963-966`); bij een import ook
  in `koppelingForm` (`sales/schermen.js:392-396`).
- **Routes, functie of taak:** `DELETE /api/offertes/:id` (`sales.mjs:858`); de databasefunctie `offerte_wissen`
  (`migraties/1013-termijnen-en-verwijderen.sql:41-57`).
- **Regels:** geen akkoord, geen project, geen factuur (`sales.mjs:861-863`); de functie controleert dat zelf nog eens
  (`migraties/1013-termijnen-en-verwijderen.sql:44-48`). Zij wist `offerte_versie` (met een vlag die de trigger toelaat), `offerte_mail`,
  `offerte_inkoop` en de `offerte` (`migraties/1013-termijnen-en-verwijderen.sql:49-54`); `offerte_tekening` gaat mee via `ON DELETE CASCADE`
  (`migraties/986-offerte-lang.sql:8`). Tabellen van andere modules met een verwijzing zonder cascade (`offerte_web`, `offerte_link`,
  `offerte_web_upload`, `zending`) worden niet gewist (`migraties/1232-webofferte.sql:13`, `migraties/1320-offerte-link.sql:10`,
  `migraties/1253-webofferte-upload.sql:8`, `migraties/1189-klantportaal.sql:54`); wat er dan gebeurt is `[onbekend]` (zie knelpunten).
  Het detail toont vooraf waarom verwijderen niet kan (`sales.mjs:709-710`). Audit `offerte.verwijderd` of `offerte.import_verwijderd` met
  alleen klant en versie (`sales.mjs:865`).
- **Gegevens:** wist `offerte`, `offerte_versie`, `offerte_mail`, `offerte_inkoop`, `offerte_tekening`; leest `factuur`.
- **Toets:** `toets-offerteimport.mjs:348-361` (rechten, akkoord, wissen van een vaste versie).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'DELETE /api/offertes/:id'` | `sales.mjs:858` |
| `offerte_wissen`, `offerteversie_slot` | `migraties/1013-termijnen-en-verwijderen.sql:41`, `migraties/1013-termijnen-en-verwijderen.sql:25` |
