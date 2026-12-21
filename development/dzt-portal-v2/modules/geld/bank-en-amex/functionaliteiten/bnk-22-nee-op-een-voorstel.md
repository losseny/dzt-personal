# BNK-22 Nee op een voorstel

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar wijst een voorstel van het model af. Het voorstel verdwijnt en komt bij een volgende ronde zonder maand niet terug.
- **Stand in v1:** aan (`amex/amex.mjs:446-453`).
- **Wie:** alleen de eigenaar; ieder ander 404 (`amex/amex.mjs:447`).
- **Schermen:** AMEX, knop Nee bij een voorstel (`sales/schermen.js:1155-1159`, `sales/schermen.js:1169`).
- **Routes, functie of taak:** `POST /api/amexvoorstelnee` (`amex/amex.mjs:446`).
- **Regels:** `id` verplicht (`amex/amex.mjs:448`). Wist soort, project en reden van het voorstel; zonder voorstel 404 (`amex/amex.mjs:449-450`). `voorstel_op` blijft staan, zodat de automaat de regel niet opnieuw voorlegt (`amex/amex.mjs:445`, `amex/amex.mjs:243-244`, `migraties/1329-amex-voorstel.sql:11`). Met de knop Voorstel voor een periode komt de regel wel opnieuw mee (`amex/amex.mjs:238-241`). Audit `amex.voorstel_nee` (`amex/amex.mjs:451`).
- **Gegevens:** schrijft `amex_transactie`.
- **Toets:** `amex/toets.mjs:290-291`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/amexvoorstelnee'` | `amex/amex.mjs:446` |
