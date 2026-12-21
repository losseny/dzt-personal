# BNK-27 De eigen rekening voor de vergoeding

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar legt het IBAN en de tenaamstelling vast waarop DZT het zakelijke deel van de kaart vergoedt.
- **Stand in v1:** aan (`amex/amex.mjs:524-529`).
- **Wie:** alleen de eigenaar; ieder ander 404 (`amex/amex.mjs:516`).
- **Schermen:** AMEX, knop Mijn rekening (invullen) met een venster (`sales/schermen.js:1191-1197`, `sales/schermen.js:1225`).
- **Routes, functie of taak:** `POST /api/amexinstelling` zonder `begindag` (`amex/amex.mjs:515`, `amex/amex.mjs:524-529`).
- **Regels:** een IBAN met een fout controlegetal is 400 (`amex/amex.mjs:524`, `ibanGeldig` uit `inkoop/batch.mjs:12`). Tenaamstelling 2 tot en met 70 tekens (`amex/amex.mjs:525`). Wordt opgeslagen in `instelling` `amex_vergoeding` met het IBAN zonder spaties in hoofdletters (`amex/amex.mjs:526-527`, `normIban` uit `inkoop/batch.mjs:9`). Audit `amex.instelling` zonder inhoud (`amex/amex.mjs:528`).
- **Gegevens:** schrijft `instelling`.
- **Toets:** `amex/toets.mjs:181`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/amexinstelling'` | `amex/amex.mjs:515` |
| venster `rekening` | `sales/schermen.js:1191` |
