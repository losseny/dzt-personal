# LRN-18 Inspreken met de microfoon

**Module:** [Learning](../../learning.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elk tekstveld (reflectie, vijf vragen, inleveren, losse opdracht, stage, Vraag erover, Aanpassen) staat een microfoonknop; ingesproken tekst komt achter wat er al staat. Nakijken en versturen doet de gebruiker zelf.
- **Stand in v1:** aan, alleen in een browser met spraakherkenning; anders een melding (`learning.js:149-150`) `[gecontroleerd]`.
- **Wie:** iedereen die schrijft; bij meekijken en alleen lezen is de knop verborgen (`learning.js:576`, `learning.js:714`, `learning.js:769`).
- **Schermen:** elk veld gemaakt met `veld` (`learning.js:142-160`).
- **Routes, functie of taak:** geen route; de spraakherkenning van de browser (`SpeechRecognition`, taal `nl-NL`, `learning.js:149-151`).
- **Regels:** alleen definitieve resultaten worden toegevoegd (`learning.js:154`). Geen toegang tot de microfoon geeft een melding (`learning.js:155`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`. Of de spraak via een dienst van de browsermaker gaat, ligt buiten de code `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `veld`, `MIC` | `learning.js:142`, `learning.js:98` |
