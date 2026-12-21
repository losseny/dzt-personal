# BNK-28 Het betaalbestand voor de vergoeding

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een SEPA-bestand (pain.001) met één betaling van DZT aan de eigenaar voor het zakelijke deel van een periode. De eigenaar uploadt en tekent het zelf bij de bank; het portaal betaalt nooit (commentaar `amex/amex.mjs:7-8`).
- **Stand in v1:** aan (`amex/amex.mjs:480-491`).
- **Wie:** alleen de eigenaar; ieder ander 404 (`amex/amex.mjs:481`).
- **Schermen:** AMEX, knop Betaalbestand vergoeding, alleen als de eigen rekening is ingevuld en de periode af is (`sales/schermen.js:1222`, `sales/schermen.js:1224`).
- **Routes, functie of taak:** `GET /api/amexbetaling?maand=` (`amex/amex.mjs:480`); `pain001` (`inkoop/batch.mjs:81`), `betaalInstelling` (`inkoop/inkoop.mjs:37`).
- **Regels:**
  - 409 als er nog in te delen is, als zakelijk nul of minder is, als de periode al vergoed is, als het eigen IBAN of de naam ontbreekt en als het IBAN van DZT ontbreekt (`amex/amex.mjs:483-487`).
  - Eén betaling: het zakelijke totaal, aan het eigen IBAN, met `msgId` `DZT-AMEX-<maand>`, end-to-end `AMEX-<maand>` en de omschrijving "Vergoeding AMEX <periode>" (`amex/amex.mjs:488-489`).
  - Bestandsnaam `vergoeding-amex-<maand>.xml` (`amex/amex.mjs:490`).
  - Geen audit in deze route.
- **Gegevens:** leest `amex_transactie`, `amex_vergoeding`, `instelling`.
- **Toets:** `amex/toets.mjs:140`, `amex/toets.mjs:180`, `amex/toets.mjs:187`, `amex/toets.mjs:195`.
- **Zekerheid:** `[gecontroleerd]`. `pain001` en `betaalInstelling` zijn niet gelezen (module Inkoop).

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/amexbetaling'` | `amex/amex.mjs:480` |
