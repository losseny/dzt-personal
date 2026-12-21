# OFF-39 Open offertes voor het Kantoor

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een leesfunctie die de offertes geeft die uitstaan (verstuurd) en die in concept zijn, met nummer, titel, status, datum en klant,
  zonder bedragen. Het Kantoor gebruikt hem als bron.
- **Stand in v1:** aan; aangeroepen door `kantoor/bronnen.mjs:316`. `[gecontroleerd]`.
- **Wie:** geen rechtencontrole in de functie; wie hem ziet bepaalt het Kantoor (module `kantoor-motor`) `[onbekend]`.
- **Schermen:** geen scherm in deze module.
- **Routes, functie of taak:** `openOffertes` (`sales.mjs:1242-1247`).
- **Regels:** alleen status verstuurd of concept, gesorteerd op datum met lege datums achteraan, gesplitst in `uit` en `concept`
  (`sales.mjs:1244-1246`). Geen bedragen (`sales.mjs:1242`).
- **Gegevens:** leest `offerte`, `klant`.
- **Toets:** `kantoor/toets.mjs:444`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `openOffertes` | `sales.mjs:1243` |
| Gebruik | `kantoor/bronnen.mjs:316` |
