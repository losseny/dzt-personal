# KTH-28 Het screenshot van een melding openen

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de melder of de eigenaar opent het screenshot dat bij een melding is bewaard.
- **Stand in v1:** aan (`kantoor/feedback.mjs:301-310`). `[gecontroleerd]`.
- **Wie:** de melder zelf of de eigenaar; voor een ander vindt de rijbeveiliging niets en volgt 404 (`kantoor/feedback.mjs:306-308`, `migraties/1062-feedback.sql:37`). Niet de agent (`kantoor/feedback.mjs:303`). Op het portaal via `PORTAAL_PAD`, voor de stagiair via `STAGIAIR_ROUTES` (`server.mjs:267`, `server.mjs:328`).
- **Schermen:** Feedback in het portaal, de link Screenshot (`portaal/portaal.js:1626`, module home).
- **Routes, functie of taak:** `GET /api/feedbackbeeld?id=<id>` (`kantoor/feedback.mjs:302`).
- **Regels:** `id` een positief geheel getal, anders 400 (`kantoor/feedback.mjs:304-305`). Alleen een rij met een beeld (`kantoor/feedback.mjs:307`). Het antwoord geeft het bestand, het type en een naam `feedback-<id>.png` of `.jpg` (`kantoor/feedback.mjs:309`). Hoe de server dit als bestand uitlevert, is niet nagelezen `[onbekend]`.
- **Gegevens:** leest `feedback.beeld`, `beeld_type`.
- **Toets:** `kantoor/toets-feedback.mjs:135-138`.
- **Zekerheid:** `[gecontroleerd]`, behalve de uitlevering.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/feedbackbeeld'` | `kantoor/feedback.mjs:302` |
