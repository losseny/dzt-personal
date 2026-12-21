# CAR-09 Care-uren buiten het gewone urenvoorstel

**Module:** [Care](../../care.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** uren op een project met een Care-contract komen niet in het gewone voorstel om uren te factureren; het contract factureert ze zelf. Zolang een contract loopt, kan het facturatiemodel van het project niet wisselen.
- **Stand in v1:** aan. `[gecontroleerd]`.
- **Wie:** geen eigen recht; geldt voor iedereen die facturen of projecten beheert.
- **Schermen:** geen eigen scherm; het venster wijst erop (`sales/schermen.js:1889`).
- **Routes, functie of taak:** in de module facturen sluiten twee query's uren uit die binnen de looptijd van een contract op hetzelfde project vallen (`facturen.mjs:180`, `facturen.mjs:702`). `PUT /api/projecten/:id` weigert een ander facturatiemodel met 409 zolang er een lopend contract is (`server.mjs:892-895`). `POST /api/care` zet `facturatiemodel = 'care'` (`care.mjs:161`).
- **Regels:** de uitsluiting kijkt naar de datums van het contract, niet naar `facturatiemodel` (`facturen.mjs:180`). Annuleren of crediteren zet ook regels met `care_contract_id` vrij (`facturen.mjs:545`).
- **Gegevens:** leest `care_contract`, `uur`, `project`.
- **Toets:** `toets.mjs:853` (Care-uren niet in het gewone urenvoorstel).
- **Zekerheid:** `[gecontroleerd]` voor de genoemde regels; de rest van `facturen.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| Uitsluiting in het urenvoorstel | `facturen.mjs:180`, `facturen.mjs:702` |
| Slot op het facturatiemodel | `server.mjs:892-895` |
