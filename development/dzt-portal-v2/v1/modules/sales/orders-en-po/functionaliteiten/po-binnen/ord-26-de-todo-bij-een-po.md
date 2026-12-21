# ORD-26 De todo bij een PO

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** voor elke verwerkte PO komt er een todo met prioriteit High en domein Sales in Kleine to-do's (Notion), met een titel als "PO <nummer> <naam>: bestelling versturen en factuur klaarzetten" en een volgende stap die zegt wat de regel vond en wat de eigenaar nog moet doen.
- **Stand in v1:** alleen als beleid `po` op `aan` staat (beginwaarde `schaduw`) en de server een Notion-koppeling meegeeft; zonder Notion de code `geen_notion` (`po/po.mjs:295`, `po/po.mjs:346`, `server.mjs:1958`). `[gecontroleerd]`.
- **Wie:** geen gebruiker.
- **Schermen:** geen scherm in deze module; het todo-id staat bij de order als volgende stap "Todo in Kleine to-do's" (`orders/orders.mjs:329`, `orders/scherm.js:119`).
- **Routes, functie of taak:** `eenPo` stap 6 (`po/po.mjs:345-350`); `todoTekst` (`po/po.mjs:187-205`); `maakGesprekTodo` van `mail/notion-todo.mjs` (`po/po.mjs:25`, `po/po.mjs:348`).
- **Regels:**
  - De tekst volgt wat er gebeurde: voorstel klaar, eerder voorstel, geannuleerd concept, bestaande factuur, geen of meer offertes, onbekende klant, bestelvoorstel klaar, geen of meer quotes, geen inkoopregels, elk verschil en een ontbrekende aanvrager (`po/po.mjs:187-202`).
  - Titel hooguit 200 tekens (`po/po.mjs:204`).
  - Gekoppeld aan het Gmail-gesprek van de PO, markering `po:<id>`; het todo-id gaat in `po_order.todo_id` (`po/po.mjs:348-349`).
- **Gegevens:** schrijft `po_order`; extern Notion via `maakGesprekTodo`.
- **Toets:** `po/toets.mjs:103-129`.
- **Zekerheid:** `[gecontroleerd]`; `maakGesprekTodo` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `todoTekst`, stap 6 | `po/po.mjs:187`, `po/po.mjs:346` |
