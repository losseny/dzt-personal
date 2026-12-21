# VRL-16 De schakelaars zetten op de server

**Module:** [Verlof](../verlof.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een beheerscript zet Verlof uit, aan voor alleen de eigenaar of aan voor het team; het toont de stand en wie nog geen contracturen in HR heeft.
- **Stand in v1:** aan; het script bestaat als `npm run verlof` (`package.json:106`).
- **Wie:** wie op de server een opdrachtregel heeft; het script opent de database als eigenaar (`verlof/beheer.mjs:11`).
- **Schermen:** geen scherm; de opdrachtregel (`verlof/beheer.mjs:1-5`).
- **Routes, functie of taak:** `verlof/beheer.mjs` met het argument `stand`, `team`, `eigenaar` of `uit` (`verlof/beheer.mjs:8-10`).
- **Regels:** `team` zet `verlof` en `verlof.team` aan; `eigenaar` zet `verlof` aan en `verlof.team` uit; `uit` zet beide uit; `stand` verandert niets (`verlof/beheer.mjs:9`, `verlof/beheer.mjs:13`). Een ander argument geeft de gebruikstekst en stopt (`verlof/beheer.mjs:10`). Daarna leest het de twee vlaggen en noemt de actieve HR-mappen met een account zonder `contract_min` (`verlof/beheer.mjs:14-17`; de tekst noemt de eigenaar bij naam, naam niet overgenomen). Geen audit bij het zetten `[gecontroleerd]` (`verlof/beheer.mjs:13`).
- **Gegevens:** schrijft en leest `feature_flag`; leest `hr_medewerker`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `STAND` en het zetten | `verlof/beheer.mjs:9`, `verlof/beheer.mjs:13` |
| Wie zonder contracturen | `verlof/beheer.mjs:15` |
