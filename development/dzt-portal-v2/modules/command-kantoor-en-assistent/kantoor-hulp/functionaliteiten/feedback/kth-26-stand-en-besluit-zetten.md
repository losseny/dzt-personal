# KTH-26 De stand en het besluit van een melding zetten

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet een melding op nieuw, gezien, opgepakt, klaar of niet. Bij Uitvoeren typt hij zijn besluit erbij; de melding gaat dan op opgepakt en wacht op uitvoering in een gesprek (KTH-30). Klaar geeft de melder een belletje.
- **Stand in v1:** aan (`kantoor/feedback.mjs:259-289`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar; een ander krijgt 404 (`kantoor/feedback.mjs:261`). Op het portaal staat de route alleen in de lijst van de eigenaar (`server.mjs:308`); de agent krijgt 404 (`kantoor/feedback.mjs:260`).
- **Schermen:** Feedback in het portaal: Opgepakt, Klaar en Niet doen (`portaal/portaal.js:1600`), Uitvoeren met het veld Mijn besluit en de knop Volgens advies (`portaal/portaal.js:1640-1649`); een vraag via de chat zet een nieuwe melding op gezien (`portaal/portaal.js:1664`). Module home.
- **Routes, functie of taak:** `POST /api/feedbackstand` (`kantoor/feedback.mjs:259`).
- **Regels:**
  - Alleen `id`, `stand` uit `STANDEN` en eventueel `besluit`; anders 400 (`kantoor/feedback.mjs:21`, `kantoor/feedback.mjs:264-265`).
  - Een besluit alleen met de stand `opgepakt`, 1 tot 2000 tekens (`kantoor/feedback.mjs:266-267`), alleen bij een melding (`kantoor/feedback.mjs:278`). Een nieuw of bijgewerkt besluit zet `besluit_op` en maakt `uitvoer_op` leeg (`kantoor/feedback.mjs:277-278`).
  - Klaar mag niet met de hand als de melding op opgepakt staat met een besluit: 409 (`kantoor/feedback.mjs:269-272`); klaar komt dan van de uitvoering (KTH-31).
  - Terug naar nieuw of gezien wist het besluit; nieuw, gezien en niet wissen `uitvoer_op` (`kantoor/feedback.mjs:274-276`).
  - Klaar geeft de melder één belletje "Je feedback is opgelost" zonder tekst, niet bij een melding van de eigenaar zelf; een fout daarin houdt de stand niet tegen (`kantoor/feedback.mjs:279-283`, `kantoor/feedback-claude.mjs:63-66`).
  - Onbekend id: 404 (`kantoor/feedback.mjs:286`). Het log noemt alleen dat er een besluit was, nooit de tekst (`kantoor/feedback.mjs:262-263`, `kantoor/feedback.mjs:287`).
  - De melder ziet het besluit nooit (KTH-23, `kantoor/feedback.mjs:164`, `kantoor/feedback.mjs:184`).
- **Gegevens:** schrijft `feedback.stand`, `besluit`, `besluit_op`, `uitvoer_op`; `inbox` via `inbox_meld`.
- **Toets:** `kantoor/toets-feedback.mjs:109-126`, `kantoor/toets-feedback.mjs:162-182`; `releases/toets.mjs:73-91`; het slot in `portaal/toets.mjs:36`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/feedbackstand'`, `STANDEN` | `kantoor/feedback.mjs:259`, `kantoor/feedback.mjs:21` |
| `belMelder` | `kantoor/feedback-claude.mjs:64` |
| `voerUit` in het portaal | `portaal/portaal.js:1646` |
