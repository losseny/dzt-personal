# PUI-52 Licenties importeren uit een plan

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een eenmalig commando zet licenties uit een plan (JSON, buiten de repo) in de tabel `licentie`: droog of met `--schrijf`.
- **Stand in v1:** aan, als commando `node scripts/licentie-import.mjs <plan.json> [--schrijf]` (`scripts/licentie-import.mjs:5-6`). `[gecontroleerd]`.
- **Wie:** wie het commando draait.
- **Schermen:** geen.
- **Routes, functie of taak:** `besluit` (`scripts/licentie-import.mjs:21-28`), het commando (`scripts/licentie-import.mjs:39-79`); een eigen toets met `toets` als argument (`scripts/licentie-import.mjs:30-38`).
- **Regels:**
  - Een SLC buiten de vaste vorm of een product dat op ` Test` of ` Pilot` eindigt wordt overgeslagen (`scripts/licentie-import.mjs:47`).
  - Per SLC een transactie met slot: bestaat de actuele rij, dan bijwerken; anders een nieuwe actuele rij (`scripts/licentie-import.mjs:49-66`).
  - Een koppeling `slc` naar een andere klant blijft staan (`conflict_slc`); een lege klant wist nooit een koppeling; zonder klant is de koppeling `vraag` (`scripts/licentie-import.mjs:21-27`).
  - Teruglezen, één actuele rij per SLC; audit `licentie.import` met alleen ids; zonder `--schrijf` een ROLLBACK (`scripts/licentie-import.mjs:67-72`).
  - Een nieuwe rij krijgt geen `bron`; de kolom valt dan terug op `agreement` (`scripts/licentie-import.mjs:57-59`, `migraties/1470-licenties-overzicht.sql:7`).
- **Gegevens:** schrijft `licentie`.
- **Toets:** de ingebouwde toets van `besluit` (`scripts/licentie-import.mjs:30-38`); niet in `package.json` gevonden, dus niet in de keten.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `besluit`, het commando | `scripts/licentie-import.mjs:21`, `scripts/licentie-import.mjs:39` |
