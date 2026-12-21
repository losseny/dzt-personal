# KTH-25 Het overzicht voor de eigenaar: meldingen, rapport en check-in

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar leest de laatste honderd meldingen en check-ins van iedereen met naam, de indeling van het model, het oordeel van Claude en zijn eigen besluit; daarbij een weekrapport van deze en vorige week en het overzicht van de check-in: wie hem invulde en wie nog niet, de antwoorden en het gemiddelde over acht weken.
- **Stand in v1:** aan (`kantoor/feedback.mjs:163-178`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar: `cc.eigenaar` en het e-mailadres van de eigenaar (`isFitEigenaar`, `fit/routes.mjs:17`, `kantoor/feedback.mjs:161`, `kantoor/feedback.mjs:163`). Een ander met `?alle=1` krijgt zijn eigen weergave (KTH-23). De rijbeveiliging laat de eigenaar alle rijen lezen (`migraties/1062-feedback.sql:37`).
- **Schermen:** Feedback in het portaal (`/portaal#feedback`, `feedbackScherm`, `portaal/portaal.js:1580`, `portaal/portaal.js:2789`, module home); de regels op Home voor open meldingen en de check-in (`portaal/portaal.js:393`, `portaal/portaal.js:399`); de knop Volgende (`volgende/volgende.mjs:43`, module home). Command toont alleen een verwijzing naar het portaal (`app.js:1519-1523`).
- **Routes, functie of taak:** `GET /api/feedback?alle=1` (`kantoor/feedback.mjs:159`, `kantoor/feedback.mjs:163-178`); `weekRapport` (`kantoor/feedback.mjs:73-84`); `overzichtWeek` (`kantoor/feedback.mjs:45`).
- **Regels:**
  - De honderd nieuwste rijen, beide soorten, met naam, `gebruiker_id`, `ai_*`, `besluit` en de week van de melding (`kantoor/feedback.mjs:164-166`).
  - Het rapport per week: aantal meldingen, per soort (met `nog_niet` voor wat nog niet is ingedeeld), open (stand `nieuw`), aantal check-ins, gemiddeld cijfer op één decimaal en de namen van wie een gesprek wil (`kantoor/feedback.mjs:73-84`, `kantoor/feedback.mjs:177`). Het rapport rekent alleen over deze honderd rijen.
  - De check-in: de open week, anders de laatst gesloten (`kantoor/feedback.mjs:45`, `kantoor/feedback.mjs:169`); het team is iedereen die actief is, niet in `GEEN_TEAM` en niet de eigenaar (`kantoor/feedback.mjs:170-171`); de antwoorden van die week (`kantoor/feedback.mjs:172-173`); per week het aantal en het gemiddelde over de laatste 56 dagen (`kantoor/feedback.mjs:174-175`).
- **Gegevens:** leest `feedback`, `gebruiker`, `release`.
- **Toets:** `kantoor/toets-feedback.mjs:78-86`, `kantoor/toets-feedback.mjs:184-222`.
- **Zekerheid:** `[gecontroleerd]`. De inhoud van check-ins valt onder HR-achtige gegevens; hier staat alleen wat het scherm kan en wie erbij mag.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Tak `alle=1` | `kantoor/feedback.mjs:163` |
| `weekRapport`, `overzichtWeek` | `kantoor/feedback.mjs:73`, `kantoor/feedback.mjs:45` |
| `feedbackScherm` | `portaal/portaal.js:1580` |
