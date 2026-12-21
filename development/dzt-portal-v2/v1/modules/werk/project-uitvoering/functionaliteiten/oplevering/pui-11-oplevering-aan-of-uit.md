# PUI-11 De oplevering per project aan- of uitzetten

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de oplevering bestaat alleen voor een project waar een rij in `oplevering` met `aan` staat; een commando zet hem aan of uit en toont de stand.
- **Stand in v1:** per project; zonder rij of met `aan = false` geeft elke route van de oplevering 404 (`oplevering/oplevering.mjs:210-217`). `[gecontroleerd]`.
- **Wie:** wie het commando draait (database-rol `eigenaar`, `scripts/oplevering.mjs:12`). In de app is er geen route om hem aan te zetten.
- **Schermen:** geen scherm voor de schakelaar. Staat hij aan, dan toont de projectpagina de knop Oplevering (`werk/projecten.mjs:421-422`, `werk/scherm.js:2208`).
- **Routes, functie of taak:** `npm run oplevering -- stand | aan <project-id> | uit <project-id>` (`package.json:63`, `scripts/oplevering.mjs:1-21`).
- **Regels:**
  - Een onbekend project geeft een fout en schrijft niets (`scripts/oplevering.mjs:15`).
  - Aan of uit is een upsert op `project_id`; uitzetten laat wat ingevuld is en een getekend rapport staan (`scripts/oplevering.mjs:4`, `scripts/oplevering.mjs:16`).
  - De knop op de projectpagina alleen voor `werk.gebruiken` en niet voor een partner (`werk/projecten.mjs:422`).
  - De app mag `oplevering` en `oplevering_punt` niet wissen (`migraties/1229-oplevering.sql:46-48`).
- **Gegevens:** schrijft en leest `oplevering`; leest `project`, `klant`.
- **Toets:** `oplevering/toets.mjs:111`, `oplevering/toets.mjs:332`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het commando | `scripts/oplevering.mjs:7` |
| `uit.oplevering` op de projectpagina | `werk/projecten.mjs:422` |
