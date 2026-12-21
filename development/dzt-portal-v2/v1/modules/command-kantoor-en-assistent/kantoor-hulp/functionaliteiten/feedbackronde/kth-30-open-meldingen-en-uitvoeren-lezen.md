# KTH-30 De feedbackronde leest open meldingen en wat uitgevoerd moet worden

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een opdrachtregel voor de geplande feedbackronde van Claude buiten het portaal. `open` geeft de meldingen die een oordeel nodig hebben, `vandaag` het aantal opgeloste van vandaag, `uitvoeren` de meldingen waar de eigenaar een besluit bij zette.
- **Stand in v1:** aan als script; de geplande taak zelf staat buiten de repo (`~/.claude/scheduled-tasks/feedback-ronde`, `kantoor/feedback-claude.mjs:2-3`) `[onbekend]` of en hoe vaak die draait.
- **Wie:** alleen lokaal, met de databaserol `eigenaar` (`kantoor/feedback-claude.mjs:4`, `kantoor/feedback-claude.mjs:89-90`). `uitvoeren` alleen in een gesprek met de eigenaar, op zijn woord; de geplande ronde gebruikt het niet (`kantoor/feedback-claude.mjs:11-12`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `node kantoor/feedback-claude.mjs open|vandaag|uitvoeren` (`kantoor/feedback-claude.mjs:87-115`).
- **Regels:**
  - `open`: meldingen op nieuw of gezien zonder oordeel van Claude, of met een vraag waarop de melder na het oordeel antwoordde; oudste eerst, hooguit 20 (`kantoor/feedback-claude.mjs:94-97`). Met de rol van de melder en `alleen_oordeel` (KTH-32), alleen of er een screenshot is en nooit het beeld zelf (`kantoor/feedback-claude.mjs:94`, `kantoor/feedback-claude.mjs:3`). `open` legt het begin van een run vast in de instelling `feedback.ronde` met het aantal open meldingen (`kantoor/feedback-claude.mjs:43`, `kantoor/feedback-claude.mjs:99`).
  - `vandaag`: het aantal meldingen met oordeel `opgelost` op de dag van vandaag in Europe/Amsterdam (`kantoor/feedback-claude.mjs:107-110`). Het commentaar noemt een grens van drie per dag (`kantoor/feedback-claude.mjs:7`); de code dwingt die grens niet af.
  - `uitvoeren`: meldingen op opgepakt met een besluit, op volgorde van het besluit, hooguit 30, met het besluit en het advies van Claude (`kantoor/feedback-claude.mjs:101-103`). Ze krijgen `uitvoer_op` (de stap Bouw, KTH-29) als die nog leeg was (`kantoor/feedback-claude.mjs:104-105`).
  - Het e-mailadres van de eigenaar staat hard in het script (`kantoor/feedback-claude.mjs:88`, namen niet overgenomen).
  - Een onbekende opdracht geeft een fout en exitcode 1 (`kantoor/feedback-claude.mjs:114-115`).
- **Gegevens:** leest `feedback`, `gebruiker`; schrijft `feedback.uitvoer_op`, `instelling` (`feedback.ronde`).
- **Toets:** geen toets gevonden voor de opdrachtregel zelf; de onderdelen in KTH-31 tot en met KTH-34.
- **Zekerheid:** `[gecontroleerd]` voor het script; de geplande taak `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Opdrachtregel | `kantoor/feedback-claude.mjs:87` |
| `RUN_SQL` | `kantoor/feedback-claude.mjs:43` |
