# SCH-31 De chatknop in de kopbalk

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een eigen knop voor chat en vermeldingen naast het belletje, met een teller.
- **Stand in v1:** aan voor wie `teambord` waar heeft in `/api/ik` (`dzt-schil.js:717`, `dzt-schil.js:996`), alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` (`dzt-schil.js:656-658`). `[gecontroleerd]`.
- **Wie:** wie `teambord` heeft; de server beslist.
- **Schermen:** `header.kop` en `.appbar` (of daarin `.ov-rechts`) van elke schil op het portaal (`dzt-schil.js:1285-1288`); op een scherm van ten hoogste 1080 px breed is de knop in `.appbar` verborgen (`dzt-schil.js:992`).
- **Routes, functie of taak:** geen eigen route. `chatKnop` (`dzt-schil.js:993-1005`).
- **Regels:** zonder `teambord` wordt de knop verwijderd (`dzt-schil.js:996`). Staat `window.dztGesprekken` op de pagina (uit `inbox.js`, module zoeken-en-inbox), dan opent de klik dat venster; anders is de knop een link naar `/werk#chat` (`dzt-schil.js:998`). De teller is `window.dztGesprekTeller` en wordt bijgewerkt bij het event `dzt-gesprekteller` (`dzt-schil.js:1001`, `dzt-schil.js:1006`). De knop zet `data-chaticoon` = `1` op `<html>` en geeft het event `dzt-chaticoon` (`dzt-schil.js:997`). De stijl van de knop wordt door het script zelf in de pagina gezet (`dzt-schil.js:992`).
- **Gegevens:** geen.
- **Toets:** geen toets gevonden voor de knop.
- **Zekerheid:** `[gecontroleerd]`; wat `inbox.js` met `dzt-chaticoon` doet is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `chatKnop` | `dzt-schil.js:993` |
