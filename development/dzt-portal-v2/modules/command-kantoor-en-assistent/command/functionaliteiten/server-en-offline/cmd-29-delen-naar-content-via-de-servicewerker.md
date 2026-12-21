# CMD-29 Delen naar DZT Content via de servicewerker

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een video die via Delen naar `/content/deel` wordt gestuurd, zet de servicewerker in een eigen cache en stuurt door naar
  `/content#gedeeld`; die pagina uploadt hem daarna in delen.
- **Stand in v1:** aan in `sw.js`. De rest hoort bij module marketing-en-content (`content/content.webmanifest`, volgens het commentaar).
- **Wie:** iedereen met de werker.
- **Schermen:** doorgestuurd naar `/content#gedeeld`.
- **Routes, functie of taak:** `sw.js:29-38`.
- **Regels:** alleen een `POST` op dezelfde origin naar precies `/content/deel` (`sw.js:31`); het bestand uit het veld `video` gaat in de
  cache `dzt-gedeeld` onder `/content/gedeeld` met type en naam in de koppen (`sw.js:33-34`); antwoord 303 naar `/content#gedeeld`
  (`sw.js:35`). Reden volgens het commentaar: één `POST` door de tunnel heeft een grens van 100 MB (`sw.js:29-30`).
- **Gegevens:** Cache Storage `dzt-gedeeld`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]` voor `sw.js`; het uploaden zelf is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Delen in de werker | `sw.js:29-38` |
