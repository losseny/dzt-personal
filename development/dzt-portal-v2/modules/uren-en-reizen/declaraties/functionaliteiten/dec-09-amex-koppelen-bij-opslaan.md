# DEC-09 Een bon aan een Amex-afschrijving koppelen bij opslaan

**Module:** [Declaraties](../declaraties.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na elke opslag van een bon zoekt het portaal voor alle bonnen en ritten die met Amex zijn betaald en nog los staan een afschrijving met hetzelfde bedrag. Is er precies één, dan wordt hij gekoppeld.
- **Stand in v1:** aan; geen flag; geen scherm.
- **Wie:** loopt mee met DEC-02, DEC-03 en DEC-07.
- **Schermen:** geen scherm. Het resultaat staat in Ritten en bonnen (module Ritten en reiskosten).
- **Routes, functie of taak:** `koppelAmex(c)` uit `ritten.mjs` (`ritten.mjs:129-140`), aangeroepen in `declaraties.mjs:89`, `declaraties.mjs:104` en `declaraties.mjs:136`.
- **Regels:**
  - Zonder rit-id gaan alle open ritten en bonnen met `betaald = 'amex'` door de koppeling, niet alleen deze bon (`ritten.mjs:130-133`).
  - Zelfde bedrag, afschrijving van 3 dagen voor tot 7 dagen na de datum, nog niet aan een rit of bon gekoppeld; alleen bij precies één kandidaat (`ritten.mjs:125-127`, `ritten.mjs:136-138`).
  - Een bon hangt aan hooguit één afschrijving en een afschrijving aan hooguit één bon (`migraties/019-declaraties.sql:27`).
  - Bij aanpassen en corrigeren gaat de koppeling los als bedrag of betaalwijze verandert (`declaraties.mjs:100`, `declaraties.mjs:134`).
- **Gegevens:** schrijft `declaratie.amex_id`, `rit.amex_id`; leest `amex_transactie`.
- **Toets:** `toets.mjs:2154` (bon gekoppeld na inleveren).
- **Zekerheid:** `[gecontroleerd]`. De functie zelf hoort bij de module Ritten en reiskosten (RIT-22).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `koppelAmex` | `ritten.mjs:129` |
| Aanroepen | `declaraties.mjs:89`, `declaraties.mjs:104`, `declaraties.mjs:136` |
