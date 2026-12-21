# URN-20 Agenda overnemen op eigen klik

**Module:** [Uren](../uren.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de zekere afspraken van een periode in één keer als uren schrijven; de rest blijft suggestie met de reden.
- **Stand in v1:** aan voor de route; geen flag in de code van de route (`uren.mjs:947-952`) of van `neemAgendaOver` (`uren.mjs:527-555`). Het enige scherm, de knop Agenda overnemen, hoort bij Command `#uren`, dat is doorgestuurd (`app.js:121`, `app.js:389-390`, `app.js:129-143`; zie URN-45). `[gecontroleerd]`.
- **Wie:** `uur.eigen`, alleen de eigen agenda.
- **Schermen:** Command `#uren`, knop Agenda overnemen (`app.js:749-757`).
- **Routes, functie of taak:** `POST /api/agenda` (`uren.mjs:947-952`); functie `neemAgendaOver` (`uren.mjs:527-555`).
- **Regels:** zonder gekoppelde agenda 409 (`uren.mjs:950`). Na de filters van `werktijd` (`uren.mjs:532`) wordt per afspraak overgeslagen met een reden: al geboekt als de titel in een notitie op die dag staat (`uren.mjs:539`), geen projectvoorstel (`uren.mjs:540`), twijfel (`uren.mjs:541`), overlap met een eerdere afspraak op die dag (`uren.mjs:537`, `uren.mjs:542`), of een geweigerde keuring (`uren.mjs:552`). De notitie wordt `<titel> — uit agenda` (`uren.mjs:545`). Op eigen klik blijft `bron` leeg (`uren.mjs:548`). Audit `uur.aangemaakt` met de bron en de soort voorstel (`uren.mjs:549`).
- **Gegevens:** schrijft `uur`.
- **Toets:** `toets.mjs:983`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/agenda'`, `neemAgendaOver` | `uren.mjs:947`, `uren.mjs:527` |
