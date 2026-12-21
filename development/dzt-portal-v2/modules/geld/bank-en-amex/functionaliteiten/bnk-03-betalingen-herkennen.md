# BNK-03 Betalingen herkennen: voorstellen bij bijschrijvingen

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij elke bijschrijving zonder factuur zoekt het portaal openstaande facturen die erbij kunnen horen, op factuurnummer in de omschrijving of op hetzelfde bedrag. Het is een voorstel; koppelen is een klik (BNK-04).
- **Stand in v1:** aan (`bank.mjs:163-180`, `bank.mjs:287`).
- **Wie:** `geld.lezen` om de voorstellen te zien (`bank.mjs:255`); de knoppen om te koppelen alleen met `factuur.betaling` (`sales/schermen.js:1029`).
- **Schermen:** Analyse, blok Betalingen herkennen (`sales/schermen.js:1025-1029`); het Overzicht telt ze in Te doen (`sales/schermen.js:1091`).
- **Routes, functie of taak:** `voorstellen` (`bank.mjs:163`), gegeven in `GET /api/geld` als `voorstellen` (`bank.mjs:287`).
- **Regels:**
  - Open facturen: status `uitgegeven`, soort `factuur`, niet betaald en een open bedrag (`OPEN_CENT`, BNK-13) boven nul (`bank.mjs:165-166`).
  - Bijschrijvingen: bedrag positief, zonder factuur, boekdatum in de laatste 400 dagen, hooguit 500, nieuwste eerst (`bank.mjs:168-169`).
  - Sterk: het factuurnummer staat als los getal in de omschrijving (`bank.mjs:171`, `bank.mjs:173`). Klopt ook het bedrag, dan is de reden "factuurnummer en bedrag", anders "factuurnummer (ander bedrag: deelbetaling?)" (`bank.mjs:175`).
  - Zwak, alleen als er geen sterke is: hetzelfde bedrag en een boekdatum op of na de factuurdatum (`bank.mjs:174`, `bank.mjs:176`).
  - Hooguit drie kandidaten per bijschrijving (`bank.mjs:177`).
- **Gegevens:** leest `factuur`, `klant`, `bank_transactie`.
- **Toets:** `toets.mjs:798`, `toets.mjs:800`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `voorstellen` | `bank.mjs:163` |
| blok Betalingen herkennen | `sales/schermen.js:1025` |
