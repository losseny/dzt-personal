# SCH-03 De lichte stand: dezelfde schermen zonder zware effecten

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de pagina krijgt het attribuut `data-licht`. De stijl laat dan blur, zware schaduwen, beweging en de vaste achtergrond weg.
- **Stand in v1:** aan; geen flag; de lichte stand is de standaard (`dzt-schil.js:43-46`). `[gecontroleerd]`.
- **Wie:** iedereen; per toestel te kiezen met `localStorage` `dzt-licht`. Een knop daarvoor is in `dzt-schil.js` niet gevonden `[onbekend]` waar de gebruiker dit zet.
- **Schermen:** elke pagina met `dzt-schil.js`.
- **Routes, functie of taak:** geen route. Het blok op `dzt-schil.js:40-47`.
- **Regels:** `dzt-licht` = `aan` zet de stand altijd; `dzt-licht` = `uit` zet hem nooit (`dzt-schil.js:46`). Zonder keuze: aan op een zwak toestel (ten hoogste 4 kernen, ten hoogste 4 GB of de instelling minder beweging, `dzt-schil.js:45`) en aan op elke pagina zonder het attribuut `data-klant` op `<html>` (`dzt-schil.js:46`). De pagina's met `data-klant` zijn `klantportaal/login.html` en `klantportaal/mijn.html`. In de lichte stand telt een getal met `data-tel` niet op (`dzt-schil.js:580`) en sluit het zoekvenster zonder wachttijd (`dzt-schil.js:1105`). De stijl staat buiten de laag (`dzt-app.css:635-652`).
- **Gegevens:** geen tabel; `localStorage` `dzt-licht` per toestel en adres.
- **Toets:** `portaal/toets.mjs:107` (het blok uit `dzt-schil.js` en het deel van `dzt-app.css`).
- **Zekerheid:** `[gecontroleerd]`; welke pagina de keuze `dzt-licht` aanbiedt is niet gezocht buiten de bronnen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| het blok De lichte stand | `dzt-schil.js:40` |
| `:root[data-licht]` | `dzt-app.css:640` |
