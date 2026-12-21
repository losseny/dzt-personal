# PUI-07 Voortgang in Mijn DZT

**Module:** [Project-uitvoering](../../project-uitvoering.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de klant ziet in Mijn DZT per project dezelfde items en tellingen, alleen lezen.
- **Stand in v1:** achter de flag `voortgang` (true) (`klantportaal/routes.mjs:365`). `[gecontroleerd]`.
- **Wie:** de klant in Mijn DZT; de rechten van Mijn DZT horen bij de module Klantportaal.
- **Schermen:** Mijn DZT (scherm in `klantportaal/`, niet gelezen).
- **Routes, functie of taak:** de route van Mijn DZT in `klantportaal/routes.mjs:363-368` roept `rijenVan` (`voortgang/routes.mjs:41`) en `samenvatting` (`voortgang/voortgang.mjs:71`) aan.
- **Regels:**
  - De notitie en het moment van wijzigen gaan niet mee: alleen sleutel, groep, naam, stand, diagnose, actie en onderdelen (`klantportaal/routes.mjs:367`).
  - Alleen projecten met items (`klantportaal/routes.mjs:366`).
  - De status-PDF staat voor de klant in Reports met zicht `openbaar` (`migraties/1430-klantstand-en-zicht.sql:16`).
- **Gegevens:** leest `voortgang_rij`, `projectdoc_punt`.
- **Toets:** `voortgang/toets.mjs:174`.
- **Zekerheid:** `[gecontroleerd]` voor de gelezen regels; het scherm van Mijn DZT is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de route van Mijn DZT, `rijenVan` | `klantportaal/routes.mjs:363`, `voortgang/routes.mjs:41` |
