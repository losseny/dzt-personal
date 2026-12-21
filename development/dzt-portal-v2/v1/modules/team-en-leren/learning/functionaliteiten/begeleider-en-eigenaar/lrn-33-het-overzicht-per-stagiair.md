# LRN-33 Het overzicht per stagiair

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de begeleider en de eigenaar zien per stagiair de route, de begeleider, het dagplan, waar het vastloopt, de reis, de opdrachten met hun inleveringen, de vijf vragen per stuk, Week 0 en de onboarding-checklist. Bovenaan chips om mee te kijken en de losse opdrachten om te keuren.
- **Stand in v1:** aan `[gecontroleerd]`.
- **Wie:** de eigenaar (alle profielen) en wie begeleidt (zijn eigen stagiairs, RLS `lezen` op `learning.profiel`, `migraties/961-learning.sql:143`). Zonder reflectie-antwoorden en eigen vragen (`learning/routes.mjs:141`).
- **Schermen:** `#overzicht` (`learning.js:681-690`); de kaart per stagiair (`learning.js:819-843`).
- **Routes, functie of taak:** `GET /api/learning` (deel `stagiairs`, `learning/routes.mjs:257`); `status` (`learning/routes.mjs:142-187`); `profielen` (`learning/routes.mjs:188-189`).
- **Regels:**
  - "Waar het vastloopt" komt alleen uit wat er gebeurt: een stuk drie werkdagen niet geopend, een opdracht vijf werkdagen zonder inlevering, een teruggegeven opdracht zonder nieuwe inlevering, drie keer Even terugkijken in twee weken, de huisregels na drie werkdagen niet bevestigd (`learning/routes.mjs:154-164`).
  - Alleen de nieuwste inlevering van een stuk telt in de voortgang (`learning/routes.mjs:60`, `learning/routes.mjs:515-516`).
  - Het eigen profiel van wie kijkt staat niet in de lijst (`learning/routes.mjs:189`).
  - Zonder verbinding staat de lijst niet op het toestel; de schil zegt dat (`learning.js:684`).
- **Gegevens:** leest de tabellen van LRN-05.
- **Toets:** `learning/toets.mjs:383`, `learning/toets.mjs:474`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `status`, `profielen`, `werkdagenTussen` | `learning/routes.mjs:142`, `learning/routes.mjs:188`, `learning/routes.mjs:32` |
| `overzichtScherm`, `stagiairKaart`, `deelnemerChips` | `learning.js:681`, `learning.js:819`, `learning.js:692` |
