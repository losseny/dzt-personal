# BNK-06 Banktransacties van een periode lezen

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de transacties van de bank tussen twee datums, met het nummer van de gekoppelde factuur.
- **Stand in v1:** aan (`bank.mjs:329-335`).
- **Wie:** `geld.lezen` (`bank.mjs:214`, `bank.mjs:330`).
- **Schermen:** geen scherm gevonden dat deze route aanroept (zoeken op `banktransacties` in `.js`, `.mjs` en `.html` geeft alleen de koppelroute, de toetsen en `server.mjs:302`).
- **Routes, functie of taak:** `GET /api/banktransacties?van=&tot=` (`bank.mjs:329`).
- **Regels:** `van` en `tot` zijn datums en `van` ligt niet na `tot`, anders 400 (`bank.mjs:332`). Hooguit 2000 regels, nieuwste eerst (`bank.mjs:333-334`). Geeft rekening, boekdatum, bedrag, tegenpartij, omschrijving, soort en factuurnummer.
- **Gegevens:** leest `bank_transactie`, `factuur`.
- **Toets:** geen toets gevonden.
- **Zekerheid:** `[gecontroleerd]`. Wie de route buiten de schermen gebruikt, is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/banktransacties'` | `bank.mjs:329` |
