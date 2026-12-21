# BNK-18 Alle AMEX-perioden op een rij

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** per afschriftperiode het aantal regels, het totaal op de kaart, zakelijk, privé, nog in te delen, of hij vergoed is en uit welke bestanden de regels komen.
- **Stand in v1:** aan (`amex/amex.mjs:386-403`).
- **Wie:** alleen de eigenaar; ieder ander 404 (`amex/amex.mjs:387`).
- **Schermen:** AMEX, tabel AMEX per periode; een klik opent de periode (`sales/schermen.js:1206-1214`). Geld, tegel AMEX en Te doen (`sales/schermen.js:1048`, `sales/schermen.js:1056`, `sales/schermen.js:1062`, `sales/schermen.js:1068`).
- **Routes, functie of taak:** `GET /api/amexperioden` (`amex/amex.mjs:386`).
- **Regels:**
  - Alle regels van `amex_transactie` met hun import, verdeeld over perioden met `periodeVan` (`amex/amex.mjs:389-399`).
  - Nieuwste periode eerst (`amex/amex.mjs:400`).
  - Het commentaar zegt dat betalingen aan AMEX er niet in zitten (`amex/amex.mjs:384`); de route filtert daar niet op. De PDF-lezer maakt van de betaling geen regel (`amex/pdf.mjs:94`); of een CSV-export betalingen bevat, is `[onbekend]`.
- **Gegevens:** leest `amex_transactie`, `amex_import`, `amex_vergoeding`, `instelling`.
- **Toets:** `amex/toets.mjs:138`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/amexperioden'` | `amex/amex.mjs:386` |
| tabel op het scherm | `sales/schermen.js:1206` |
