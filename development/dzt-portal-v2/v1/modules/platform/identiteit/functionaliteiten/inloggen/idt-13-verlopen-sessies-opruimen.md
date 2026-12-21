# IDT-13 Verlopen sessies opruimen

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een achtergrondtaak verwijdert sessies die verlopen zijn.
- **Stand in v1:** aan (`server.mjs:2208`).
- **Wie:** het systeem.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** de taak `opruimen` (`server.mjs:2208`) met `ruimOp` (`achtergrond.mjs:270-276`).
- **Regels:** Een sessie gaat weg als `verloopt` of `max_tot` voorbij is (`achtergrond.mjs:272`). Dat geldt voor elke rij in `sessie`, ook die met een adres van een andere login. Dezelfde taak ruimt ook op voor andere modules (`achtergrond.mjs:271`, `achtergrond.mjs:273-274`, `server.mjs:2208`); zie [achtergrondtaken](../../achtergrondtaken.md).
- **Gegevens:** schrijft `sessie` (verwijderen).
- **Toets:** `toets.mjs:308-329`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `ruimOp` | `achtergrond.mjs:270` |
| De taak `opruimen` | `server.mjs:2208` |
