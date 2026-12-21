# MLN-32 Kleine to-do's in PostgreSQL of Notion

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** één functie met de vorm van de Notion-API beantwoordt alle vragen over Kleine to-do's. Met de flag aan komt alles uit de tabel `todo`; al het andere gaat door naar Notion. Zo werken alle schrijvers en lezers ongewijzigd.
- **Stand in v1:** achter de flag `todo.postgres`, beginwaarde false (`migraties/1210-todo.sql:19-21`, `mail/todo-db.mjs:21`). Met de flag uit gaat alles naar Notion (`mail/todo-db.mjs:78`). `[gecontroleerd]`.
- **Wie:** geen gebruiker; elke aanroeper van `notionTodo` (`server.mjs:1721`).
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `maakTodoNotion` (`mail/todo-db.mjs:74-107`), `past` (`mail/todo-db.mjs:31-54`), `normaal` (`mail/todo-db.mjs:57-64`), `alsUuid` (`mail/todo-db.mjs:24`); de echte Notion-client `maakNotion` (`mail/notion-todo.mjs:50-63`); de koppeling in `server.mjs:1719-1721`.
- **Regels:**
  - De Notion-client: versie `2025-09-03`, time-out 30 seconden, bij 429 hooguit drie pogingen met een wachttijd van hooguit tien seconden; een fout krijgt de code `notion_<status>` (`mail/notion-todo.mjs:35`, `mail/notion-todo.mjs:50-63`). De sleutel komt uit het geheim `notion-cc` (`server.mjs:1719`).
  - Met de flag aan: een query op de bron van Kleine to-do's leest de hele tabel zonder `weg`, nieuwste eerst, filtert in de code en geeft pagina's van hooguit 100 met een cursor op id (`mail/todo-db.mjs:79-88`).
  - Een nieuwe pagina in die bron wordt een rij met een eigen uuid (`mail/todo-db.mjs:89-93`).
  - GET en PATCH op een pagina die in de tabel staat, lezen of werken de rij bij; `in_trash` of `archived` zet `weg`; een onbekende pagina gaat door naar Notion (`mail/todo-db.mjs:94-104`).
  - Filters: alleen equals, contains en leeg op tekst en titel; equals, does_not_equal en leeg op select en status; equals op checkbox; and en or. Een onbekend filter gooit (`mail/todo-db.mjs:10-11`, `mail/todo-db.mjs:31-54`). Tekst vergelijkt zonder op hoofdletters te letten (`mail/todo-db.mjs:42`).
  - Weghalen bestaat niet; `weg` telt nergens meer mee (`mail/todo-db.mjs:12`).
  - Zonder Notion-sleutel en met de flag uit: 404 als fout (`mail/todo-db.mjs:75`).
- **Gegevens:** schrijft en leest `todo`; leest `feature_flag`.
- **Toets:** `mail/toets-todo-db.mjs:17-83` (filters, vlag uit en aan, schrijvers, Vandaag, pagina's, doorgaan naar Notion).
- **Zekerheid:** `[gecontroleerd]`. Of de flag in productie aan staat is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakTodoNotion`, `past`, `normaal` | `mail/todo-db.mjs:74`, `mail/todo-db.mjs:31`, `mail/todo-db.mjs:57` |
| `maakNotion` | `mail/notion-todo.mjs:50` |
| `notionTodo` | `server.mjs:1721` |
