# VND-17 Een todo maken uit een meeting of uit het gesprek

**Module:** [Vandaag en dag](../../vandaag-en-dag.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een nieuwe todo uit een actiepunt van de meetingnotities (na Ja van de eigenaar) of uit wat de eigenaar in het gesprek met Claude zegt. Dezelfde opdracht nog eens geeft dezelfde todo.
- **Stand in v1:** aan (`vandaag/todo.mjs:119-155`).
- **Wie:** alleen de eigenaar (`vandaag/todo.mjs:117`).
- **Schermen:** geen eigen scherm; de motor van het Kantoor (actie `nieuw`, `vandaag/todo.mjs:119-120`) en MCP `todo_maken` (actie `gesprek`, `mcp-tools.mjs:192-210`).
- **Routes, functie of taak:** `POST /api/todo` met `actie: 'nieuw'` of `actie: 'gesprek'` (`vandaag/todo.mjs:121`, `vandaag/todo.mjs:134`); schrijvers `maakLosseTodo` en `maakGesprekTodo` uit `mail/notion-todo.mjs`.
- **Regels:**
  - Nieuw: titel 3 tot 200 tekens, markering `meeting:<event>:<0-4>` (`vandaag/todo.mjs:122-124`).
  - Gesprek: titel 3 tot 200, volgende stap 3 tot 500, klant 2 tot 100, thread een Gmail-id, prioriteit High, Medium of Low, domein DZT, Sales of Finance, markering `gesprek:<uuid>`, datum vandaag tot een jaar vooruit, status Today, Inbox of ThisWeek, bij aankomst alleen kantoor (`vandaag/todo.mjs:135-145`, `vandaag/todo.mjs:25-31`).
  - Privé gaat niet als todo via het gesprek: 403 (`vandaag/todo.mjs:146`).
  - De klant komt achter de titel als hij er nog niet in staat (`vandaag/todo.mjs:147`).
  - Niet teruggelezen = 502, anders 409 (`vandaag/todo.mjs:127`, `vandaag/todo.mjs:151`).
  - Audit `todo.nieuw` en `todo.gesprek` (`vandaag/todo.mjs:129`, `vandaag/todo.mjs:153`).
- **Gegevens:** de to-do-lijst via `notion` (`[onbekend]`); `audit_event`.
- **Toets:** geen toets gevonden in de gelezen blokkoppen.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Actie `nieuw` en `gesprek`, `geldigeDatum` | `vandaag/todo.mjs:119-155`, `vandaag/todo.mjs:25` |
