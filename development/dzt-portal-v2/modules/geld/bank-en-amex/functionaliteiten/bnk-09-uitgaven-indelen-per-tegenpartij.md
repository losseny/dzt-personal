# BNK-09 Uitgaven indelen per tegenpartij

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uitgaven zonder categorie staan gegroepeerd per tegenpartij. Eén keuze deelt alle transacties van die tegenpartij in en wordt standaard onthouden voor volgende afschriften.
- **Stand in v1:** aan (`bank.mjs:294-328`).
- **Wie:** lezen met `geld.lezen` (`bank.mjs:295`); indelen met `bank.import` (`bank.mjs:310`, `sales/schermen.js:1239`).
- **Schermen:** Analyse, blok Nog in te delen (`sales/schermen.js:1036`, `sales/schermen.js:1234-1249`).
- **Routes, functie of taak:** `GET /api/geldindelen` (`bank.mjs:294`), `POST /api/geldindelen` (`bank.mjs:309`); `tegenpartij` (`bank.mjs:133`).
- **Regels:**
  - De sleutel van een tegenpartij is `iban:<IBAN>`, anders `naam:` met de eerste drie woorden van de naam in kleine letters, zonder cijfers en leestekens (`bank.mjs:133`). Bij AMEX is de omschrijving de naam (`bank.mjs:298`, `bank.mjs:323`).
  - Lijst: bankafschrijvingen zonder categorie en zonder AMEX-afrekening, plus AMEX-regels met een positief bedrag, soort `zakelijk` en zonder categorie (`bank.mjs:296-298`). Hooguit 1000 regels, gegroepeerd, op bedrag aflopend, hooguit 100 groepen (`bank.mjs:299`, `bank.mjs:306`). Het scherm toont er 25 (`sales/schermen.js:1248`).
  - Indelen: de sleutel past op `^(iban|naam):.{0,200}$` (`bank.mjs:313`); de categorie bestaat en is actief (`bank.mjs:315-316`).
  - Onthouden is standaard aan; nooit voor de lege sleutel `naam:` (`bank.mjs:311-314`). Onthouden schrijft of vervangt de regel in `geld_regel` (`bank.mjs:317-318`). Het scherm stuurt geen `onthoud` mee en onthoudt dus altijd (`sales/schermen.js:1242`).
  - Alleen transacties zonder categorie krijgen de nieuwe categorie (`bank.mjs:320-325`).
  - Audit `geld.ingedeeld` met sleutel, categorie, onthouden en aantal (`bank.mjs:326`).
- **Gegevens:** leest en schrijft `bank_transactie`, `amex_transactie`, `geld_regel`; leest `geld_categorie`.
- **Toets:** `toets.mjs:801-812`; `amex/toets.mjs:170` (privé niet in de lijst).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `tegenpartij` | `bank.mjs:133` |
| `'GET /api/geldindelen'`, `'POST /api/geldindelen'` | `bank.mjs:294`, `bank.mjs:309` |
| `indelenKaart` | `sales/schermen.js:1234` |
