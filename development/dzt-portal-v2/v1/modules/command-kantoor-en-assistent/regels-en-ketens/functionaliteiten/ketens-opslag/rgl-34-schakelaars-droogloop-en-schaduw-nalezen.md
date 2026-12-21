# RGL-34 Schakelaars, droogloop en schaduw nalezen

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een opdracht op de server zet de vier schakelaars van mail en ketens aan of uit, toont welke stappen nu vanzelf zouden veranderen (droogloop, niets schrijven) en toont wat de rondes wacht en volgende de laatste zeven dagen in de schaduw zouden doen.
- **Stand in v1:** aan, alleen met de hand. `[gecontroleerd]`.
- **Wie:** wie de opdracht op de server draait, met de databaserol `eigenaar` (`scripts/ketens.mjs:20`).
- **Schermen:** geen scherm; `npm run ketens -- stand | aan|uit [beantwoord|klaar_todo|wacht|volgende] | droogloop | schaduw` (`package.json:101`, `scripts/ketens.mjs:1-6`).
- **Routes, functie of taak:** `scripts/ketens.mjs:13-46`.
- **Regels:**
  - Zonder woord zet `aan` of `uit` `mail.klaar_todo` en `ketens.beantwoord` samen; `wacht` en `volgende` alleen bij naam (`scripts/ketens.mjs:14-18`, `scripts/ketens.mjs:22`).
  - Droogloop gebruikt de kandidaten van RGL-28 tot en met RGL-30 en toont namen van ketens en stappen in de console (`scripts/ketens.mjs:23-35`).
  - Schaduw leest `keten.wacht_schaduw` en `keten.volgende_schaduw` uit `audit_event` van de laatste zeven dagen (`scripts/ketens.mjs:36-43`).
  - Er is geen controle vooraf bij het aanzetten (`scripts/ketens.mjs:22`).
- **Gegevens:** schrijft `feature_flag`; leest `audit_event` en de ketens.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`. Het bestand staat in `scripts/` en is in de indeling van een andere module.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `scripts/ketens.mjs` | `scripts/ketens.mjs:13` |
