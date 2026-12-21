# SCH-16 Antwoord geven op een vraag over je melding

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** heeft de feedbackronde een vraag gesteld over een eerdere melding, dan staat die bovenaan het feedbackvenster met een antwoordveld.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). `[gecontroleerd]`.
- **Wie:** de melder zelf (de server geeft alleen de eigen meldingen in `mijn`).
- **Schermen:** het feedbackvenster (SCH-15).
- **Routes, functie of taak:** `POST /api/feedbackantwoord` met `id` en `antwoord` (`dzt-schil.js:774-775`; module van de feedback).
- **Regels:** getoond worden de meldingen met `claude_oordeel` = `vraag` zonder `antwoord` (`dzt-schil.js:751`, `dzt-schil.js:767-768`). Een leeg antwoord wordt niet verstuurd (`dzt-schil.js:772`). Het verzoek draagt een `idempotency-key` (`dzt-schil.js:774`). Lukt het niet, dan blijft het veld staan met de knoptekst Lukte niet, probeer opnieuw (`dzt-schil.js:776`).
- **Gegevens:** geen eigen tabel.
- **Toets:** geen toets gevonden voor het scherm.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het blok met vragen | `dzt-schil.js:768-780` |
