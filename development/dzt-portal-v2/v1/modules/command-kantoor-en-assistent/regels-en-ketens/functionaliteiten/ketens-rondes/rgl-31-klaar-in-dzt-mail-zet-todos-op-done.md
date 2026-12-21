# RGL-31 Klaar in DZT Mail zet de todo's op dat gesprek op Done

**Module:** [Regels en ketens](../../regels-en-ketens.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** zet de eigenaar een gesprek in DZT Mail op Klaar, dan gaan de open todo's in Kleine to-do's met hetzelfde Gmail-gesprek op Done. Een todo bij een offerte die nog loopt gaat niet op Done: met het beleid `offertetodo` aan op Waiting, anders blijft hij staan.
- **Stand in v1:** achter de flag `mail.klaar_todo` (beginwaarde false, `migraties/303-mail-sync.sql:4-5`). `[gecontroleerd]`.
- **Wie:** alleen de eigenaar (`server.mjs:463`).
- **Schermen:** de knop Klaar in DZT Mail (module Mail-kern); deze functie draait daarna (`server.mjs:462-466`, `naKlaar`).
- **Routes, functie of taak:** `sluitTodos` (`ketens/mailsync.mjs:39-76`), `todoMagDicht` (`ketens/mailsync.mjs:26-30`), `offerteTodoOpen` (`ketens/mailsync.mjs:33`).
- **Regels:**
  - Hooguit `MAX_TODO` (5) todo's per keer, uit een query van 20 (`ketens/mailsync.mjs:21`, `ketens/mailsync.mjs:51-52`).
  - Mag dicht: niet in de prullenbak of gearchiveerd, hetzelfde Gmail-gesprek, status niet Done of Archived, Domain niet Private, niet Sensitive (`ketens/mailsync.mjs:26-30`). Per todo vlak voor het schrijven vers gelezen (`ketens/mailsync.mjs:55-56`).
  - Offerte loopt: een salesgesprek (gekoppelde offerte, sales-actie of prijsaanvraag) of Domain Sales, zonder akkoord of afwijzing (`ketens/mailsync.mjs:43-48`, `ketens/mailsync.mjs:33`).
  - Alleen de Status wordt geschreven, daarna teruggelezen; audit `todo.klaar`, `todo.klaar_onbekend`, `todo.wacht`, `todo.wacht_onbekend` of `todo.offerte_open` op `notion_todo` (`ketens/mailsync.mjs:57-69`).
  - Een fout gooit nooit; Klaar in DZT Mail blijft staan en de fout staat in het antwoord (`ketens/mailsync.mjs:72-75`).
- **Gegevens:** leest `mail_threads`, `mail_actie_beleid`, `offerte`, `mail_actie`, `mail_weging`; schrijft todo's via `notionTodo` (module Mail naar werk) en `audit_event`.
- **Toets:** `ketens/toets.mjs:251-312`.
- **Zekerheid:** `[gecontroleerd]`. Waar `notionTodo` op het meetpunt heen schrijft is niet gelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `sluitTodos`, `todoMagDicht`, `offerteTodoOpen` | `ketens/mailsync.mjs:39`, `ketens/mailsync.mjs:26`, `ketens/mailsync.mjs:33` |
| `naKlaar` | `server.mjs:462` |
