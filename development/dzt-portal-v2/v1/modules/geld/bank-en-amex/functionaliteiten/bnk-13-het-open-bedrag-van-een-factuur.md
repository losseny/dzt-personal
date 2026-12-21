# BNK-13 Het open bedrag van een factuur (`OPEN_CENT`)

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een gedeelde SQL-uitdrukking voor wat er van een uitgegeven factuur nog te innen is: het totaal plus de uitgegeven creditnota's (die negatief zijn). Volledig gecrediteerd is nul: niet open en geen kandidaat om te koppelen.
- **Stand in v1:** aan (`bank.mjs:126-129`).
- **Wie:** geen eigen recht.
- **Schermen:** geen scherm.
- **Routes, functie of taak:** `OPEN_CENT` (`bank.mjs:128`). Gebruikt in deze module door `voorstellen`, `koppel` en `GET /api/geld` (`bank.mjs:166`, `bank.mjs:187`, `bank.mjs:270`); daarbuiten in `facturen.mjs:18`, `orders/orders.mjs:24`, `klantportaal/routes.mjs:18` en `financien/routes.mjs:16`.
- **Regels:** het totaal komt uit `snapshot->'totalen'->>'totaal_cent'` van de factuur en van elke creditnota met `credit_van` gelijk aan de factuur en status `uitgegeven` (`bank.mjs:128-129`). De uitdrukking verwacht de factuur als alias `f`.
- **Gegevens:** leest `factuur`.
- **Toets:** `toets.mjs:2930-2934`, `toets.mjs:2952`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `OPEN_CENT` | `bank.mjs:128` |
