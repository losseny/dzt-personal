# PRV-02 De privé-schakelaars zetten met een script

**Module:** [Privé](../../prive.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet de schakelaars van Fit, Verbouwing en Groei aan of uit, of leest de stand, met een npm-script op de server.
  Het groei-script draait ook de weekbatch of het rapport meteen en leest boeken in.
- **Stand in v1:** aan (script, geen scherm). De scripts staan in `scripts/` en horen sinds 21 december 2026 in de indeling bij deze module.
- **Wie:** wie op de server een npm-script kan draaien; het verbouwing-script opent de database als `eigenaar` (`scripts/verbouwing.mjs:7`).
- **Schermen:** geen scherm. De schakelaars zijn ook te zien onder Command, Schakelaars (`app.js:570`, module Command).
- **Routes, functie of taak:** `npm run fit` (`package.json:84`, `scripts/fit.mjs:1-3`); `npm run verbouwing` (`package.json:85`,
  `scripts/verbouwing.mjs:1-11`); `npm run groei` (`package.json:87`, `scripts/groei.mjs:1-9`); `npm run meldingen -- aan|uit fit-ochtend`
  (`scripts/meldingen.mjs:8`, `scripts/meldingen.mjs:17`).
- **Regels:**
  - `fit`: `stand`, `aan`, `uit`; de import uit het oude CC is op 20 november 2026 weggehaald (`scripts/fit.mjs:4`).
  - `verbouwing`: `stand`, `aan`, `uit` op `cc.verbouwing` (`scripts/verbouwing.mjs:6-10`).
  - `groei`: schakelaars `cc.groei`, `groei.leren`, `groei.rapport`; `leren-batch`, `boeken-import`, `leren-voorbeeld`, `rapport week|maand`
    (`scripts/groei.mjs:2-9`).
  - In `scripts/fit.mjs:8` en `scripts/groei.mjs:16` staat een e-mailadres hard (namen niet overgenomen).
- **Gegevens:** schrijft `feature_flag`; `boeken-import` schrijft `personal_groei.leer_boek`.
- **Toets:** geen toets gevonden voor de scripts.
- **Zekerheid:** `[gecontroleerd]` op de koppen van de scripts; de rest van `scripts/groei.mjs` is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Script Fit | `scripts/fit.mjs:1` |
| Script Verbouwing | `scripts/verbouwing.mjs:1` |
| Script Groei | `scripts/groei.mjs:1` |
| Script Meldingen (Fit-coach) | `scripts/meldingen.mjs:8` |
