# LRN-34 Een inlevering beoordelen

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een ingeleverde opdracht vinkt de beoordelaar de checklist van de opdracht af, schrijft een opmerking en kiest Goed of Terugsturen.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** de begeleider van de stagiair of de eigenaar; nooit het eigen werk en nooit de agent (`learning/routes.mjs:518`, `learning/routes.mjs:523-525`; RLS `beoordelen`, `migraties/961-learning.sql:171-172`).
- **Schermen:** `#overzicht`, per opdracht `beoordeelBlok` (`learning.js:832`, `learning.js:852-858`).
- **Routes, functie of taak:** `POST /api/learning` met `beoordeel` (`learning/routes.mjs:517-528`).
- **Regels:** status `goed` of `terug`; opmerking hooguit 2000 tekens, bij terug minstens drie; checklist een lijst van ja of nee, hooguit 30 (`learning/routes.mjs:519-522`). Alleen de nieuwste inlevering van het stuk (`learning/routes.mjs:525`). Een trigger meldt de uitkomst in de inbox van de stagiair (`migraties/1105-inbox-breed.sql:33-46`). Een goedgekeurde opdracht telt in het seizoen (`migraties/1110-seizoen-learning.sql:32-33`; module Profiel en team).
- **Gegevens:** schrijft `learning.inlevering`.
- **Toets:** `learning/toets.mjs:474`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `case 'beoordeel'` | `learning/routes.mjs:517` |
| `beoordeelBlok` | `learning.js:852` |
