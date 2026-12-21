# KTH-27 Antwoorden op een vraag van de feedbackronde

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** stelde de feedbackronde de melder een vraag (oordeel `vraag`), dan antwoordt de melder in het portaal. De volgende ronde leest het antwoord en oordeelt opnieuw (KTH-30).
- **Stand in v1:** aan (`kantoor/feedback.mjs:290-300`). `[gecontroleerd]`.
- **Wie:** alleen de melder zelf, op zijn eigen melding (`kantoor/feedback.mjs:295`); niet de agent (`kantoor/feedback.mjs:292`). Op het portaal via `PORTAAL_PAD` (`server.mjs:267`).
- **Schermen:** Mijn meldingen in de schil van het portaal (`dzt-schil.js:774`).
- **Routes, functie of taak:** `POST /api/feedbackantwoord` (`kantoor/feedback.mjs:291`).
- **Regels:** alleen `id` en `antwoord`, 1 tot 2000 tekens na trimmen (`kantoor/feedback.mjs:293-294`). De rij moet van de aanvrager zijn, een melding, met `claude_oordeel = 'vraag'`; anders 404 (`kantoor/feedback.mjs:295-297`). Zet `antwoord` en `antwoord_op` (`kantoor/feedback.mjs:295`). Een nieuw antwoord overschrijft het vorige.
- **Gegevens:** schrijft `feedback.antwoord`, `antwoord_op` (`migraties/1132-feedback-vraag.sql:6`).
- **Toets:** `kantoor/toets-feedback.mjs:127-134`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/feedbackantwoord'` | `kantoor/feedback.mjs:291` |
