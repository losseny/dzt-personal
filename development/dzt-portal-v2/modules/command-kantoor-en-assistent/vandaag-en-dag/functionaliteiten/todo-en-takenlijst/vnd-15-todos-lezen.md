# VND-15 Todo's lezen

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de open zakelijke todo's van de eigenaar uit de to-do-lijst, gesorteerd, met prioriteit, datum, het Gmail-gesprek en de volgende stap. Met `?stand=klaar&sinds=` de todo's die sinds een datum klaar zijn.
- **Stand in v1:** aan (`vandaag/todo.mjs:83-109`). Zonder koppeling `{ gelezen: false, todos: [] }` (`vandaag/todo.mjs:85`).
- **Wie:** alleen de eigenaar, anders 404 (`vandaag/todo.mjs:84`). Het agent-account mag de route lezen (`server.mjs:380`).
- **Schermen:** bron van Open; het blok todo's in Command (`app.js:4036`); de Home van het portaal (`portaal/portaal.js:269`); MCP `todo_lezen` (`mcp-tools.mjs:212`).
- **Routes, functie of taak:** `GET /api/todo` (`vandaag/todo.mjs:83`); `naarTodo` (`vandaag/todo.mjs:34`), `sorteer` (`vandaag/todo.mjs:49`).
- **Regels:**
  - Open = status Today, Inbox of ThisWeek (`vandaag/todo.mjs:18`); weg: Domain Private, Sensitive, afgevinkt, Mijn keuze "Niet mijn actie" of "Dit klopt niet", in de prullenbak (`vandaag/todo.mjs:38-39`).
  - Volgorde: Today, ThisWeek, Inbox, dan datum, dan naam (`vandaag/todo.mjs:21`, `vandaag/todo.mjs:49-52`).
  - Doorlezen per 100, hooguit 10 pagina's; meer = fout en de vorige lezing (`vandaag/todo.mjs:22`, `vandaag/todo.mjs:67-74`).
  - Bewaard 2 minuten; tot 10 minuten oud meteen terug en op de achtergrond verversen (`vandaag/todo.mjs:22`, `vandaag/todo.mjs:56-62`). `bijgewerkt` = de laatste geslaagde lezing (`vandaag/todo.mjs:107-108`).
  - `laatsteVanDennie` bij een todo in een gesprek waarin de eigenaar als laatste schreef (`vandaag/todo.mjs:104-108`, `server.mjs:601`).
  - `bij_aankomst: 'kantoor'` als het veld Bij aankomst Kantoor is (`vandaag/todo.mjs:45-46`).
  - Klaar sinds: alleen status Done, laatst bewerkt op of na `sinds`, nooit privé of gevoelig (`vandaag/todo.mjs:87-101`).
- **Gegevens:** de to-do-lijst via de functie `notion` uit `maakTodoNotion` (`server.mjs:1721`); of die Notion of de database leest, is niet gelezen `[onbekend]`.
- **Toets:** `vandaag/toets.mjs:1-70`.
- **Zekerheid:** `[gecontroleerd]` voor de route; de opslag achter `notion` `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `naarTodo`, `sorteer`, `lees`, `leesNotion` | `vandaag/todo.mjs:34-81` |
| `maakTodoNotion` | `server.mjs:1721` |
