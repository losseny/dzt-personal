# SCH-01 Thema: licht of donker op tijd of op eigen keuze

**Module:** [Schil](../../schil.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** elke pagina die `dzt-schil.js` laadt krijgt een licht of donker thema. Zonder eigen keuze is het licht van 07:00 tot 19:00 in de tijdzone Europe/Amsterdam en daarbuiten donker. De gebruiker kan in het menu van het portaal Auto, Licht of Donker kiezen.
- **Stand in v1:** aan; geen flag. De tijdregel loopt op elke pagina met `dzt-schil.js` (`dzt-schil.js:4-18`); de keuzeknoppen staan alleen in het portaalmenu, dat alleen op de host `portal.dztechnologies.dev` of met `localStorage` `dzt-portaal` = `1` draait (`dzt-schil.js:656-658`, `dzt-schil.js:865-874`). `[gecontroleerd]`.
- **Wie:** iedereen die de pagina opent; het script wordt zonder aanmelding geserveerd (`server.mjs:1326`).
- **Schermen:** elke pagina met `dzt-schil.js`; de keuze onder Weergave in de zijbalk en de lade van het portaal (`dzt-schil.js:884`, `dzt-schil.js:930`, `dzt-schil.js:935`). Command heeft een eigen keuze in `app.js` (zie [koppelingen](../../koppelingen.md)).
- **Routes, functie of taak:** geen route. De functie `zet` als `window.dztThema` (`dzt-schil.js:5-15`); `themaKeuze` (`dzt-schil.js:865-885`).
- **Regels:** de keuze staat in `localStorage` onder `dzt-thema` met de waarden `auto`, `licht` of `donker`; zonder opslag geldt `auto` (`dzt-schil.js:6-7`). Donker als de keuze `donker` is, of als de keuze niet `licht` is en het uur 19 of later of voor 7 is (`dzt-schil.js:8-9`). De uitkomst staat in `data-thema` op `<html>` (`dzt-schil.js:10`). De regel loopt bij het laden en daarna elke 5 minuten (`dzt-schil.js:16-17`). Kiezen van Auto verwijdert de sleutel; Licht of Donker schrijft hem (`dzt-schil.js:871`). De stijl bij `data-thema=donker` staat in `dzt-app.css:34`; een afdruk blijft licht (`dzt-app.css:40-43`).
- **Gegevens:** geen tabel; `localStorage` `dzt-thema` per toestel en adres.
- **Toets:** geen toets gevonden voor de tijdregel of de keuzeknoppen (gezocht op `dztThema` in de toetsbestanden).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zet`, `window.dztThema` | `dzt-schil.js:5`, `dzt-schil.js:15` |
| `themaKeuze` | `dzt-schil.js:865` |
| `:root[data-thema=donker]` | `dzt-app.css:34` |
