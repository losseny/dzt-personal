# PDO-46 Neryx-boxen en schakelaars beheren

**Module:** [Project-documenten](../../project-documenten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de server een box voor een project aanmaken (de sleutel verschijnt één keer), een box intrekken, de twee vlaggen zetten en zien wat Neryx in de schaduw zou wijzigen.
- **Stand in v1:** aan als script `node scripts/neryx-box.mjs stand|nieuw|intrekken|schaduw|aan|schaduw-aan|uit` (`scripts/neryx-box.mjs:1-6`). Het script staat in `scripts/`, dat volgens de indeling bij een andere module hoort. `[gecontroleerd]`.
- **Wie:** wie op de server het script draait, als de rol `eigenaar` van de database; de app zelf kan geen box aanmaken (`scripts/neryx-box.mjs:1`, `scripts/neryx-box.mjs:18`, `migraties/1425-neryx-documentatie.sql:37-38`).
- **Schermen:** geen scherm; de opdrachtregel.
- **Routes, functie of taak:** `scripts/neryx-box.mjs`.
- **Regels:** `nieuw` maakt 32 willekeurige bytes als base64url en bewaart alleen de sha256; label 1 tot 60 tekens (`scripts/neryx-box.mjs:14`, `scripts/neryx-box.mjs:24-27`). `intrekken` zet `actief` op false (`scripts/neryx-box.mjs:29`). `aan` zet beide vlaggen aan, `schaduw-aan` alleen `neryx.doc`, `uit` beide uit (`scripts/neryx-box.mjs:31-33`). `schaduw` toont de laatste 100 open schaduwwaarnemingen met alleen veldnamen en ids (`scripts/neryx-box.mjs:34-38`). Elke opdracht toont daarna de vlaggen, de boxen en het aantal open waarnemingen per soort, nooit sleutels (`scripts/neryx-box.mjs:39-44`).
- **Gegevens:** schrijft `neryx_box`, `feature_flag`; leest `neryx_waarneming`, `project`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `scripts/neryx-box.mjs` | `scripts/neryx-box.mjs:11` |
