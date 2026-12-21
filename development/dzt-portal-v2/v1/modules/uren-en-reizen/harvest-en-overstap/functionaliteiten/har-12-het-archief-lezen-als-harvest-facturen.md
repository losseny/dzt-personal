# HAR-12 Het archief lezen als Harvest-facturen

**Module:** [Harvest en overstap](../harvest-en-overstap.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** Financiën, Facturen, Orders, de kwartaalstand voor de board en de regels lezen de Harvest-facturen uit het eigen archief in de vorm van de Harvest-API, niet meer live uit Harvest. Een factuur die in het portaal op betaald is gezet, verschijnt als betaald.
- **Stand in v1:** aan (`server.mjs:1753-1757`).
- **Wie:** geen eigen recht; de modules die `harvest()` krijgen, keuren zelf.
- **Schermen:** geen scherm in deze module.
- **Routes, functie of taak:** `harvestUitArchief` (`harvest.mjs:211-219`); in de server `harvest = () => harvestUitArchief(db, { van: <twee jaar terug>-01-01 })` (`server.mjs:1757`), doorgegeven aan `maakFactuurRoutes` (`server.mjs:927`), `maakOrderRoutes` (`server.mjs:941`), `maakFinancienRoutes` (`server.mjs:993`), `kwartaalVoorBoard` (`server.mjs:1002`, `server.mjs:1679`) en de regelronde (`server.mjs:2287`).
- **Regels:** alleen rijen met `ruw` en een datum vanaf `van` (`harvest.mjs:215`). Een factuur met hetzelfde nummer als een uitgegeven factuur in het portaal telt niet mee (`harvest.mjs:212-213`, `harvest.mjs:216`). Volgorde: datum aflopend, dan `harvest_id` aflopend (`harvest.mjs:216`). Is `portaal_betaald_op` gezet, dan krijgt de factuur `state` `paid`, die datum als `paid_date` en `due_amount` 0 (`harvest.mjs:214`, `harvest.mjs:218`). Een leeg resultaat gooit een fout met code `archief_leeg` (`harvest.mjs:210`, `harvest.mjs:217`). `gelezen` is het laatste moment van bijwerken in het hele archief (`harvest.mjs:215`, `harvest.mjs:218`). `van` is in de server 1 januari van twee jaar terug (`server.mjs:1757`).
- **Gegevens:** leest `harvest_factuur`, `factuur`.
- **Toets:** `toets.mjs:664-666`, `toets.mjs:675`, `toets.mjs:716`, `toets.mjs:720`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `harvestUitArchief`, `harvest` in de server | `harvest.mjs:211`, `server.mjs:1757` |
