# ACH-04 De soort per taak: regel of AI

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke taak heeft een soort: `ai` als de ronde het model kan aanroepen, anders `regel`. De soort staat in één vaste lijst in de code.
- **Stand in v1:** aan.
- **Wie:** geen gebruiker.
- **Schermen:** de soort staat per taak in ACH-13 (`app.js:3282`).
- **Routes, functie of taak:** geen route; de lijst `SOORT` (`achtergrond.mjs:38-49`); `elke` neemt de soort uit de lijst of uit de parameter `soort` (`achtergrond.mjs:191-192`); `legVast` neemt hem uit de lijst (`achtergrond.mjs:235`).
- **Regels:**
  - Een naam die niet in `SOORT` staat en geen parameter krijgt, heeft geen soort (`achtergrond.mjs:191`).
  - De lijst bevat ook namen zonder eigen ronde die via `legVast` binnenkomen: `feedback-indeling`, `feedback-ronde` en `feedback-kijker` (`achtergrond.mjs:48`).
  - De toets leest `server.mjs` en `kantoor/motor.mjs`, eist dat er minstens 30 namen in `elke('...')` staan en dat elke naam de soort `regel` of `ai` heeft (`achtergrond.mjs:491-493`).
- **Gegevens:** het veld `soort` per taak, bewaard via ACH-06.
- **Toets:** `achtergrond.mjs:318-319`, `achtergrond.mjs:350`, `achtergrond.mjs:488-493`.
- **Zekerheid:** `[gecontroleerd]`. Of elke soort in de lijst klopt met wat de ronde van die taak doet, is niet nagelopen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SOORT` | `achtergrond.mjs:38` |
| De toets op de soort | `achtergrond.mjs:491-493` |
