# BNK-29 Een periode op vergoed zetten of terughalen

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar legt vast dat DZT het zakelijke deel van een periode heeft vergoed, met de datum van de betaling. Daarna ligt de indeling van die periode vast. Ongedaan haalt de vergoeding weg.
- **Stand in v1:** aan (`amex/amex.mjs:493-510`).
- **Wie:** alleen de eigenaar; ieder ander 404 (`amex/amex.mjs:494`).
- **Schermen:** AMEX, datum en knop Zet op vergoed; bij een vergoede periode de knop Ongedaan (`sales/schermen.js:1185-1190`, `sales/schermen.js:1221`, `sales/schermen.js:1226`).
- **Routes, functie of taak:** `POST /api/amexvergoeding` (`amex/amex.mjs:493`).
- **Regels:**
  - `maand` verplicht (`amex/amex.mjs:495`).
  - Met `weg`: de vergoeding wordt verwijderd; stond hij niet op vergoed, dan 409; audit `amex.vergoeding_weg` (`amex/amex.mjs:496-501`).
  - Anders: `betaald_op` is een datum (`amex/amex.mjs:502`); alles ingedeeld en zakelijk boven nul, anders 409 (`amex/amex.mjs:503-505`). Het bedrag is het zakelijke totaal van dat moment (`amex/amex.mjs:506`). Een tweede keer is 409 (`amex/amex.mjs:506-507`). Audit `amex.vergoed` met alleen de maand (`amex/amex.mjs:508`).
  - De sleutel is de eerste dag van de naamgevende maand (`amex/amex.mjs:506`, `migraties/1291-amex-maand.sql:22`).
  - Na vergoed: indelen 409 (`amex/amex.mjs:415`), begindag 409 (`amex/amex.mjs:519`), betaalbestand 409 (`amex/amex.mjs:485`).
- **Gegevens:** schrijft `amex_vergoeding`.
- **Toets:** `amex/toets.mjs:190-198`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/amexvergoeding'`, `vergoedingVan` | `amex/amex.mjs:493`, `amex/amex.mjs:322` |
