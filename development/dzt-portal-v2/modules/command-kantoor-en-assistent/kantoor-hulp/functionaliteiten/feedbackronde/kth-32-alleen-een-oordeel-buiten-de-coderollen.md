# KTH-32 Alleen een oordeel voor meldingen buiten de coderollen

**Module:** [Kantoor-hulp](../../kantoor-hulp.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een melding van iemand die geen admin, techlead of medewerker is (bijvoorbeeld een stagiair, marketing of een partner) lost de ronde niet zelf in code op, tenzij de eigenaar er een besluit bij zette. Dan alleen een oordeel: een keuze voor de eigenaar of een vraag.
- **Stand in v1:** aan, een regel zonder model (`kantoor/feedback-claude.mjs:18-29`). `[gecontroleerd]`.
- **Wie:** geldt voor de ronde (KTH-30, KTH-31) en voor `feedback-werk.mjs` (KTH-33).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `alleenOordeel` (`kantoor/feedback-claude.mjs:24-28`), `CODE_ROLLEN` (`kantoor/feedback-claude.mjs:23`), `ALLEEN_OORDEEL` (`kantoor/feedback-claude.mjs:29`).
- **Regels:** waar als de melding bestaat, geen besluit heeft en de rol van de melder niet in `CODE_ROLLEN` staat (`kantoor/feedback-claude.mjs:25-27`). `open` geeft dezelfde uitkomst als veld `alleen_oordeel` (`kantoor/feedback-claude.mjs:94`). `zet ... opgelost` weigert (`kantoor/feedback-claude.mjs:74`). `feedback-werk.mjs maak` en `uitrol` weigeren met de stap `melder` (`kantoor/feedback-werk.mjs:19-25`).
- **Gegevens:** leest `feedback`, `gebruiker`.
- **Toets:** `kantoor/toets-feedback.mjs:148-165`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `alleenOordeel`, `CODE_ROLLEN` | `kantoor/feedback-claude.mjs:24`, `kantoor/feedback-claude.mjs:23` |
