# LRN-05 Het overzicht lezen

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één leesroute geeft alles wat de schil nodig heeft: de losse opdrachten van de gebruiker, de losse opdrachten die hij keurt, zijn stage, zijn eigen kant (route, reis, Week 0, dagplan, het stuk van vandaag, de herhaling) en voor eigenaar en begeleider de stand per stagiair. Met `?kort` alleen de eigen kant, voor Home in het portaal.
- **Stand in v1:** achter de flag `learning` (LRN-01) `[gecontroleerd]`.
- **Wie:** iedereen die door de poort komt. Stagiairs alleen voor de eigenaar en wie begeleidt (`learning/routes.mjs:257`). De markeringen `ceo` en `command` alleen voor de eigenaar, niet de agent (`learning/routes.mjs:261`).
- **Schermen:** alle startschermen van Learning (`learning.js:187`); Home in het portaal leest `?kort=1` (`portaal/portaal.js:258`, module Home); Je dag in Command leest de volle route (`app.js:1308`, module Command).
- **Routes, functie of taak:** `GET /api/learning` (`learning/routes.mjs:267-271`), met `overzicht` (`learning/routes.mjs:251-263`), `zelf` (`learning/routes.mjs:193-219`) en `status` (`learning/routes.mjs:142-187`). Elk schrijvend verzoek op `POST /api/learning` geeft hetzelfde overzicht terug (`learning/routes.mjs:698`).
- **Regels:**
  - De eigen kant toont alleen stukken tot `learning.open_tot` (vandaag, of met `per_week` de zondag van deze week) (`learning/routes.mjs:195`, `migraties/1085-learning-per-week.sql:7-8`). Van latere stukken alleen onderdeel en dag (`learning/routes.mjs:203-204`).
  - Een sessie die de batch oversloeg terwijl een latere al klaarstaat, krijgt `volgtNog` (`learning/routes.mjs:201-209`).
  - De stand per stagiair bevat nooit reflectie-antwoorden of eigen vragen (`learning/routes.mjs:141`, `learning/routes.mjs:154`).
  - Een losse opdracht voor de deelnemer gaat zonder antwoordrichting en zonder AI-controle (`learning/routes.mjs:67-73`).
- **Gegevens:** leest `learning.profiel`, `learning.stuk`, `learning.stukvragen`, `learning.inlevering`, `learning.week0`, `learning.herhaal`, `learning.onboarding`, `learning.extra`, `learning.stage`, `learning.dagtaak`, `gebruiker`.
- **Toets:** `learning/toets.mjs:371` (de stagiair leest), `learning/toets.mjs:383` (geen reflectie voor anderen).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/learning'`, `overzicht`, `zelf`, `status`, `profielen` | `learning/routes.mjs:267`, `learning/routes.mjs:251`, `learning/routes.mjs:193`, `learning/routes.mjs:142`, `learning/routes.mjs:188` |
| `openTot`, `learning.open_tot` | `learning/routes.mjs:34`, `migraties/1085-learning-per-week.sql:7` |
