# BEV-18 De schakelaars zetten op de server

**Module:** [Beveiliging](../beveiliging.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** op de server zet iemand met de opdrachtregel de bot uit, in de schaduw of aan, zet hij de teammail aan of uit en leest hij de stand met tellingen.
- **Stand in v1:** aan.
- **Wie:** wie op de server `node beveiliging/bot.mjs` kan uitvoeren; het script opent de database met de rol `eigenaar` omdat alleen die rol `feature_flag` mag schrijven (`beveiliging/bot.mjs:328`).
- **Schermen:** geen scherm; alleen de opdrachtregel. Er is geen route die de vlaggen van deze module zet.
- **Routes, functie of taak:** geen route; het hoofdblok van `beveiliging/bot.mjs` (`beveiliging/bot.mjs:326-349`).
- **Regels:**
  - `stand` (of geen argument): alleen lezen (`beveiliging/bot.mjs:330`, `beveiliging/bot.mjs:345`).
  - `uit`: `beveiliging.bot` uit (`beveiliging/bot.mjs:331`).
  - `schaduw`: `beveiliging.bot` aan en `beveiliging.bot.schaduw` aan (`beveiliging/bot.mjs:332`).
  - `aan`: `beveiliging.bot` aan en `beveiliging.bot.schaduw` uit; daarna krijgen alle treffers met de stand `schaduw` de stand `nieuw`; het script meldt hoeveel (`beveiliging/bot.mjs:333-338`).
  - `teammail aan` of `teammail uit`: zet `beveiliging.teammail`; zonder tweede argument alleen de stand, met het aantal rijen in de schaduw en verstuurd (`beveiliging/bot.mjs:339-344`).
  - Een onbekende opdracht geeft de gebruiksregel en afsluitcode 2 (`beveiliging/bot.mjs:345`).
  - Elke aanroep eindigt met de stand van de bot, het aantal treffers en het aantal in de schaduw (`beveiliging/bot.mjs:346-347`).
  - De vlaggen `beveiliging.mail` en `beveiliging.voorstel` hebben geen opdracht in dit script.
  - Het script schrijft geen audit.
- **Gegevens:** leest en schrijft `feature_flag`; schrijft `advisory_treffer.stand`; leest `beveiliging_teammail`.
- **Toets:** geen toets gevonden voor het hoofdblok; de toets zet de vlaggen zelf in de database (`beveiliging/toets.mjs:190-192`).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Het hoofdblok met de opdrachten | `beveiliging/bot.mjs:326` |
| `VLAG`, `SCHADUW`, `TEAMMAIL` | `beveiliging/bot.mjs:20`, `beveiliging/melding.mjs:182` |
| `openDb` met de rol `eigenaar` | `beveiliging/bot.mjs:327-328` |
