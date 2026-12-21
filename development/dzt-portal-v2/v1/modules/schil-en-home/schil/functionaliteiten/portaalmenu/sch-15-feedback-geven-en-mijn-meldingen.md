# SCH-15 Feedback geven en Mijn meldingen

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een knop Feedback geven opent een venster met twee velden (wat gebeurde er, wat verwachtte je). Onder het formulier staan de eigen meldingen met hun stand en een voortgangsbalk.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). `[gecontroleerd]`.
- **Wie:** iedereen die het portaalmenu ziet; de knop is verborgen voor wie `command` heeft (`dzt-schil.js:929`).
- **Schermen:** de knop onder het portaalmenu (`dzt-schil.js:891`); `window.dztFeedback` voor andere schermen (`dzt-schil.js:783`).
- **Routes, functie of taak:** `POST /api/feedback` met `soort: 'melding'` (`dzt-schil.js:739-740`) en `GET /api/feedback` (`dzt-schil.js:750`); de routes horen bij de module van de feedback (map `kantoor/`). `feedback` (`dzt-schil.js:731-782`), `window.dztFbFase` (`dzt-schil.js:70-76`).
- **Regels:** het verzoek draagt een `uuid`, een `idempotency-key` en het scherm (pad en hash, ten hoogste 200 tekens) (`dzt-schil.js:739-740`). De velden zijn ten hoogste 2000 tekens; het eerste is verplicht (`dzt-schil.js:732`). Mijn meldingen toont wat de server in `mijn` geeft, met een stand in gewone taal uit `stand`, `claude_oordeel` en `antwoord` (`dzt-schil.js:751-757`); de uitleg `claude_notitie` staat er alleen bij Opgelost en Lukte niet (`dzt-schil.js:758`). De voortgangsbalk heeft vijf stappen; de fase `niet` toont alleen Niet gedaan (`dzt-schil.js:71-75`). Staat de check-in open en is hij leeg, dan staat er bovenaan een knop ernaartoe (`dzt-schil.js:764-766`). De tekst van de melding na het versturen noemt twee namen hard (`dzt-schil.js:742`, namen niet overgenomen).
- **Gegevens:** geen eigen tabel; de meldingen staan bij de module van de feedback.
- **Toets:** geen toets gevonden voor het venster (gezocht op `portaal-fb` en `dztFbFase`); `kantoor/toets-feedback.mjs` is niet gelezen.
- **Zekerheid:** `[gecontroleerd]` voor het scherm; de routes zijn niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `feedback`, `window.dztFeedback` | `dzt-schil.js:731`, `dzt-schil.js:783` |
| `window.dztFbFase` | `dzt-schil.js:70` |
