# SCH-02 Rustig: een sobere weergave

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een knop Rustig zet de hele pagina op wit met inkt en lijnen, zonder kleurvlakken, verloop, schaduw of beweging.
- **Stand in v1:** aan; geen flag. De stand wordt op elke pagina met `dzt-schil.js` toegepast (`dzt-schil.js:11-13`); de knop staat alleen in het portaalmenu (`dzt-schil.js:876-883`). `[gecontroleerd]`.
- **Wie:** iedereen die het portaalmenu ziet.
- **Schermen:** de knop Rustig naast Auto, Licht en Donker onder Weergave (`dzt-schil.js:878-884`).
- **Routes, functie of taak:** geen route. `zet` (`dzt-schil.js:11-13`); de knop in `themaKeuze` (`dzt-schil.js:876-883`).
- **Regels:** aan als `localStorage` `dzt-rustig` de waarde `aan` heeft (`dzt-schil.js:12`, `dzt-schil.js:877`). De knop schrijft `aan` of verwijdert de sleutel en zet het attribuut `data-rustig` op `<html>` (`dzt-schil.js:879-881`). De stijl staat buiten de laag `dzt` zodat hij wint van elke andere regel (`dzt-app.css:654-683`); hij zet `color-scheme:light`, ook als het thema donker is (`dzt-app.css:659`).
- **Gegevens:** geen tabel; `localStorage` `dzt-rustig` per toestel en adres.
- **Toets:** geen toets gevonden (gezocht op `dzt-rustig` in de toetsbestanden).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| de knop Rustig | `dzt-schil.js:878` |
| `:root[data-rustig]` | `dzt-app.css:659` |
