# KTM-09 Zet antwoord klaar

**Module:** [Kantoor-motor](../../kantoor-motor.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een mailvraag laat de eigenaar DZT Mail een AI-antwoordconcept maken. De secretaris meldt daarna in haar gesprek wat er gebeurde.
- **Stand in v1:** aan; het concept wordt pas gemaakt als de motor draait (`kantoor.motor`, beginwaarde false, `migraties/201-kantoor.sql:61`; `kantoor/motor.mjs:1192`). `[gecontroleerd]`
- **Wie:** de eigenaar.
- **Schermen:** de knop Zet antwoord klaar op een kaart (`app.js:10392-10393`); als voorstel van de secretaris met Ja (KTM-15).
- **Routes, functie of taak:** `POST /api/kantoor {concept: threadId}` zet een rij in de wachtrij (`kantoor/routes.mjs:582-587`); Ja op een voorstel `concept` doet hetzelfde (`kantoor/motor.mjs:563-566`); de motor roept `POST /api/v1/threads/:id/ai-draft` van DZT Mail aan (`kantoor/motor.mjs:820-833`).
- **Regels:** geen eigen model en niet in de daglimiet van het Kantoor (`kantoor/motor.mjs:819`). Vaste Idempotency-Key per opdracht (`kantoor/motor.mjs:822-823`). De zin bij elke uitkomst is vast (`CONCEPT_ZIN`, `kantoor/motor.mjs:405-411`; `kantoor/motor.mjs:828-829`). Staat er al een concept in DZT Mail, dan geen knop meer (`kantoor/bronnen.mjs:358-362`, `kantoor/bronnen.mjs:537-543`).
- **Gegevens:** schrijft `kantoor_open`, `kantoor_bericht`; leest `mail_drafts`.
- **Toets:** `kantoor/toets.mjs:398`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| tak `concept` in de route, `kantoorTik` tak `concept`, `CONCEPT_ZIN`, `metConcept` | `kantoor/routes.mjs:582`, `kantoor/motor.mjs:820`, `kantoor/motor.mjs:405`, `kantoor/bronnen.mjs:537` |
