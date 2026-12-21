# CHT-27 De schakelaar van het teambord op de server

**Module:** [Chat en teambord](../chat-en-teambord.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een script op de server om het teambord uit, aan voor de eigenaar, aan voor het hele team of per persoon te zetten en de stand te tonen.
- **Stand in v1:** aan (een script, geen vlag).
- **Wie:** wie op de server `npm run teambord` kan draaien; het script opent de database als rol `eigenaar` (`teambord/schakelaar.mjs:7`).
- **Schermen:** geen; de opdrachtregel (`package.json:104`).
- **Routes, functie of taak:** `teambord/schakelaar.mjs:1-22`.
- **Regels:**
  - `stand` (standaard): toont uit, "aan, de eigenaar" of "aan voor iedereen" en per persoon de accounts die aan staan, met naam en id (`teambord/schakelaar.mjs:6`, `teambord/schakelaar.mjs:19-21`).
  - `aan`: `teambord` aan en `teambord.team` uit; `team`: beide aan; `uit`: beide uit (`teambord/schakelaar.mjs:15-16`).
  - Bestaat een van de twee vlaggen niet, dan meldt het script dat en zet het niets voor die vlag (`teambord/schakelaar.mjs:17`).
  - `persoon <account-id of e-mail> aan|uit`: maakt of wijzigt `teambord.account:<id>`; een onbekend account stopt het script (`teambord/schakelaar.mjs:9-14`).
  - Een onbekende opdracht toont het gebruik en stopt (`teambord/schakelaar.mjs:18`).
  - Voor een proef zet `scripts/proef.mjs` met `PROEF_TEAMBORD=1` beide vlaggen aan en vult proefgegevens (`scripts/proef.mjs:154-160`; namen en e-mailadressen niet overgenomen).
- **Gegevens:** schrijft en leest `feature_flag`; leest `gebruiker`.
- **Toets:** geen toets gevonden voor het script.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het script | `teambord/schakelaar.mjs:6` |
| De npm-opdracht | `package.json:104` |
