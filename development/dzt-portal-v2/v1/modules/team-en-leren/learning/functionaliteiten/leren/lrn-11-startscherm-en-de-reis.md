# LRN-11 Het startscherm en de reis

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** wie een route volgt, ziet een dagkop met één zin, links de kaarten (uitleg, dagplan, felicitatie, stage, losse opdrachten, Mijn uren, herinneringen, Week 0, herhaling) en rechts de reis: per week een station met mijlpaal en plaatje, het station van nu groot met de sessies en het stuk van vandaag.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** wie een profiel heeft (`st.zelf`); tijdens meekijken dezelfde opbouw, alleen lezen (LRN-35).
- **Schermen:** begin (`#`), `startScherm` (`learning.js:268-296`).
- **Routes, functie of taak:** `GET /api/learning` (LRN-05). Functies `startScherm`, `dagkop`, `dagZin`, `reisBlok`, `sessieRij`, `felicitatie`, `volgendeStap`.
- **Regels:**
  - De dagzin komt uit het dagplan, anders uit het stuk van vandaag, anders uit de stand op de reis (`learning.js:255-263`).
  - Een losse opdracht die al op het dagplan staat, krijgt geen eigen kaart (`learning.js:274-275`, `learning.js:280`).
  - De kaart Mijn uren staat er alleen zonder dagplan (`learning.js:281`).
  - Een net behaalde mijlpaal krijgt één keer een felicitatie; wat al gevierd is, onthoudt het toestel (`learning.js:491-501`).
  - Onder elk stuk staat de volgende sessie en wanneer die komt (`learning.js:503-510`).
  - Wie zelf een route volgt en ook begeleidt, ziet een link naar het overzicht (`learning.js:294`).
- **Gegevens:** geen eigen opslag; `localStorage` voor de felicitatie.
- **Toets:** `learning/toets.mjs:371` (de stagiair leest); de schil zelf heeft geen toets.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `startScherm`, `dagkop`, `dagZin`, `tweeKol` | `learning.js:268`, `learning.js:252`, `learning.js:255`, `learning.js:267` |
| `reisBlok`, `sessieRij`, `felicitatie`, `volgendeStap` | `learning.js:474`, `learning.js:467`, `learning.js:491`, `learning.js:503` |
| `reisVan` (server) | `learning/route.mjs:697` |
