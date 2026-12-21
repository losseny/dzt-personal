# CMD-10 Licht en donker

**Module:** [Command](../../command.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de app is licht van 07:00 tot 19:00 en daarbuiten donker, of altijd licht of altijd donker als de gebruiker dat kiest.
- **Stand in v1:** aan.
- **Wie:** iedereen; de keuze per toestel.
- **Schermen:** de hele pagina; de keuze in Instellingen, Persoonlijk ([CMD-17](../instellingen/cmd-17-persoonlijk-weergave-onderweg-en-agenda.md)).
- **Routes, functie of taak:** `thema` (`app.js:86-93`), elke 5 minuten (`app.js:94-95`); `themaKeuze` (`app.js:85`).
- **Regels:**
  - De klok is die van Amsterdam (`app.js:89`); geeft `GET /api/moment` een andere tijd, dan volgt het thema die (`app.js:87`,
    `app.js:7584`).
  - De keuze staat in `localStorage` `dzt-thema`; zonder opslag geldt hij alleen deze sessie (`app.js:85`, `app.js:3166`).
  - `theme-color` blijft in beide thema's navy (`app.js:92`).
  - De autostand is altijd donker, los van het thema (`app.js:7153`, `index.html:1246`).
- **Gegevens:** `localStorage` `dzt-thema`; `data-thema` op `<html>`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `THEMA`, `themaKeuze`, `thema` | `app.js:72-95` |
| De opmaak per thema | `index.html:1096`, `index.html:1215-1221` |
