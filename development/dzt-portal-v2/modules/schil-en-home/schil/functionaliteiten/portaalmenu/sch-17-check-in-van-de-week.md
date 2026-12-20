# SCH-17 De check-in van de week

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een venster met een paar vragen over de week: een cijfer van 1 tot 10, of het werk goed ging (ja, deels, nee, met een reden), één verbeterpunt, eens per maand twee extra vragen en een vinkje voor een gesprek.
- **Stand in v1:** aan, alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). Of het venster opent hangt af van wat `GET /api/feedback` in `checkin` teruggeeft (`dzt-schil.js:790-792`). `[gecontroleerd]`.
- **Wie:** wie volgens de server `checkin.teamlid` is (`dzt-schil.js:792`).
- **Schermen:** het venster `checkin`, te openen vanuit het feedbackvenster (`dzt-schil.js:765`) en via `window.dztCheckin` vanuit `portaal/portaal.js` en `urenapp/urenapp.js` (`dzt-schil.js:836`).
- **Routes, functie of taak:** `GET /api/feedback` (`dzt-schil.js:790`) en `POST /api/feedback` met `soort: 'week'` (`dzt-schil.js:813-818`); module van de feedback. `checkin({ alleenAlsLeeg, klaar })` (`dzt-schil.js:789-835`).
- **Regels:** geen venster als de gebruiker geen teamlid is; met `alleenAlsLeeg` ook niet als de check-in al is ingevuld of niet open staat (`dzt-schil.js:792`). De reden wordt alleen meegestuurd bij deels of nee (`dzt-schil.js:799`, `dzt-schil.js:814`). De twee extra vragen staan er alleen als `checkin.maand` waar is (`dzt-schil.js:815`, `dzt-schil.js:829-830`). Het verbeterpunt (een onderwerp uit vijf keuzes en ten hoogste 300 tekens) gaat alleen mee als er nog geen `verbeter_id` is (`dzt-schil.js:802-803`, `dzt-schil.js:816`). Een bestaande check-in wordt voorgevuld en de knop heet dan Bijwerken (`dzt-schil.js:796-807`). De tekst in het venster noemt een termijn (open tot maandag 12:00) en 5 punten (`dzt-schil.js:824`); die regels zelf staan op de server en zijn hier niet gelezen.
- **Gegevens:** geen eigen tabel.
- **Toets:** geen toets gevonden voor het venster (gezocht op `dztCheckin`).
- **Zekerheid:** `[gecontroleerd]` voor het scherm; de termijn en de punten op de server zijn `[onbekend]` in deze module.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `checkin`, `window.dztCheckin` | `dzt-schil.js:789`, `dzt-schil.js:836` |
