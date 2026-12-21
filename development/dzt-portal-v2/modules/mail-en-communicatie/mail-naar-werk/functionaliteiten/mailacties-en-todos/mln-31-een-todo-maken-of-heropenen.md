# MLN-31 Een losse todo, een todo uit het gesprek of heropenen

**Module:** [Mail naar werk](../../mail-naar-werk.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** drie gedeelde schrijvers voor Kleine to-do's: een losse todo (bijvoorbeeld een actiepunt uit meetingnotities), een todo uit het gesprek met Claude; daarnaast het heropenen van een todo op hetzelfde mailgesprek.
- **Stand in v1:** aan; de aanroepers bepalen wanneer (`mail/notion-todo.mjs:98-184`). `[gecontroleerd]`.
- **Wie:** de aanroeper; dit bestand controleert geen rechten.
- **Schermen:** geen eigen scherm; Vandaag en de MCP-tool `todo_maken` via `vandaag/todo.mjs` (`vandaag/todo.mjs:126`, `vandaag/todo.mjs:149`).
- **Routes, functie of taak:** `maakLosseTodo` (`mail/notion-todo.mjs:98-112`), `maakGesprekTodo` (`mail/notion-todo.mjs:128-160`), `heropen` (`mail/notion-todo.mjs:167-184`).
- **Regels:**
  - Losse todo: eerst zoeken op de markering in Notes; bestaat hij, dan die; anders maken met Name, Status `Inbox`, Type `task` en Notes, dan teruglezen (`mail/notion-todo.mjs:98-112`).
  - Todo uit het gesprek: geen tweede bij dezelfde markering, een open todo op hetzelfde gesprek of een open todo met dezelfde naam, met de reden (`mail/notion-todo.mjs:129-140`). Velden: Name, Status, Type, Next Action en eventueel Priority, Domain, Due Date, Bij aankomst, Source en Gmail Thread ID, Person/Company, Source URL, Notes (`mail/notion-todo.mjs:142-151`). Teruglezen tot vijf keer met een wachttijd, omdat het zoekfilter van Notion een nieuwe pagina pas later ziet (`mail/notion-todo.mjs:155-158`).
  - Een 4xx behalve 429 is een duidelijk nee; anders beslist het teruglezen; niet teruggelezen: fout `niet_teruggelezen` (`mail/notion-todo.mjs:106-110`, `mail/notion-todo.mjs:152-158`).
  - Heropenen: elke todo op dit gesprek op `Done` of `Waiting`, niet privé en niet gevoelig, hooguit drie, gaat naar `Today` met Priority `High` en de nieuwe vraag als Next Action; vers gelezen voor het schrijven, daarna teruggelezen (`mail/notion-todo.mjs:162-184`).
  - Gebruikt door `vandaag/todo.mjs:15`, `notitie-dossier.mjs:27`, `notitie-ai.mjs:15`, `reiskosten.mjs:16`, `po/po.mjs:25`, `kantoor/tips.mjs:26`.
- **Gegevens:** de todo via de doorgegeven Notion-functie (MLN-32).
- **Toets:** `mail/toets-todo-db.mjs:36-48`, `mail/toets-todo-db.mjs:72-73`; `vandaag/toets.mjs:365`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `maakLosseTodo`, `maakGesprekTodo`, `heropen` | `mail/notion-todo.mjs:98`, `mail/notion-todo.mjs:128`, `mail/notion-todo.mjs:167` |
