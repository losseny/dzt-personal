# NOT-04 Project uit de tekst herkennen

**Module:** [Notities](../notities.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** kiest de gebruiker geen project, dan zoekt de server in titel en tekst naar een klant- of projectnaam en zet het project erbij. Het scherm meldt "Project herkend".
- **Stand in v1:** aan; geen vlag (`notities.mjs:62-64`, `notities.mjs:271`, `notities.mjs:294`).
- **Wie:** wie de notitie maakt of wijzigt.
- **Schermen:** Command (`herkend`, `app.js:2157-2158`; de keuze "Herken uit de tekst" in het venster, `app.js:502`); portaal (`portaal/portaal.js:2258`). Het scherm laat `project_id` weg zolang de gebruiker zelf geen project koos (`app.js:2156`, `portaal/portaal.js:2257`).
- **Routes, functie of taak:** binnen `POST /api/notities` (`notities.mjs:271-272`) en `PUT /api/notities/:id` (`notities.mjs:294-295`); de functie `projectUitTekst` roept `projectUitTitel` uit `uren.mjs` aan met `strikt: false` (`notities.mjs:62-64`, `uren.mjs:217`).
- **Regels:** bij een nieuwe notitie alleen als `project_id` in het verzoek ontbreekt (`notities.mjs:271`). Bij wijzigen alleen als de notitie nog geen project heeft en `project_id` ontbreekt (`notities.mjs:294`); wie het project later weghaalt, krijgt het niet terug volgens het commentaar (`notities.mjs:270`). De uitkomst gaat terug als `project_id` met `herkend: true` en staat in de audit (`notities.mjs:280-281`, `notities.mjs:300-301`). Hoe `projectUitTitel` zelf herkent, is niet gelezen `[onbekend]`; het commentaar zegt "alleen als het zeker is" (`notities.mjs:63`).
- **Gegevens:** via `projectUitTitel`; niet gelezen.
- **Toets:** geen eigen toets gevonden in de gelezen kopregels.
- **Zekerheid:** `[gecontroleerd]` voor de aanroep; de herkenning zelf `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `projectUitTekst`, `projectUitTitel` | `notities.mjs:62`, `uren.mjs:217` |
