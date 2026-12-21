# ACH-18 De AI uit: elke aanroep geeft meteen ai_uit

**Module:** [Achtergrond en AI](../../achtergrond-en-ai.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** met de stand `uit` start geen enkele aanroep van het model. De startfunctie krijgt meteen een fout met de code `ai_uit`. Het register telt dat als een pauze.
- **Stand in v1:** aan als mogelijkheid; de stand begint niet op `uit` (`ai-route.mjs:45`). Welke stand in productie staat is `[onbekend]`.
- **Wie:** geen gebruiker; aan- en uitzetten via ACH-21.
- **Schermen:** geen eigen scherm; in ACH-13 staat de stand `ai_uit` met "Model gepauzeerd" (`app.js:3242-3249`).
- **Routes, functie of taak:** geen route; de eerste regel van `metRoute` (`ai-route.mjs:94`); de verwerking in het register (`achtergrond.mjs:55`, `achtergrond.mjs:61`, `achtergrond.mjs:160-167`, `achtergrond.mjs:234`).
- **Regels:**
  - De fout komt voor de aanroep zelf en dus voor de telling van ACH-09 (`ai-route.mjs:94`).
  - Het register herkent de code aan het patroon `ai_uit` aan het eind, ook met een voorvoegsel en een streepje laag ervoor (`achtergrond.mjs:55`).
  - Een ronde die `ai_uit` teruggeeft of gooit, is een pauze: geen fout, geen succes, de reeks blijft (`achtergrond.mjs:160-167`, ACH-03).
  - `legVast` met `ai_uit` legt niets vast (`achtergrond.mjs:234`).
  - Vier taken starten hun ronde in deze stand helemaal niet (ACH-11).
- **Gegevens:** geen.
- **Toets:** `ai-route.mjs:289-293`, `achtergrond.mjs:363-370`.
- **Zekerheid:** `[gecontroleerd]`. Wat elke aanroeper met de code `ai_uit` doet, is niet per aanroeper nagelopen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De weigering in `metRoute` | `ai-route.mjs:94` |
| `AI_UIT` | `achtergrond.mjs:55` |
