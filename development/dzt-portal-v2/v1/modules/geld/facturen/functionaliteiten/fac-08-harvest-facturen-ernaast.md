# FAC-08 Harvest-facturen naast die van het portaal

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de facturen uit Harvest lezen, alleen lezen, om ze naast de portaalfacturen te tonen. Er zijn twee vormen: het hele archief (`?alle=1`) voor het overzicht en de jaargrafiek; daarnaast een korte lijst van open facturen en concepten voor de tegels.
- **Stand in v1:** aan (`facturen.mjs:281-301`). `[gecontroleerd]`.
- **Wie:** `factuur.lezen` (`facturen.mjs:282`).
- **Schermen:** het overzicht Facturen met `?alle=1` (`sales/schermen.js:1479`, `sales/schermen.js:1481`); de melding als het archief niet gelezen is (`sales/schermen.js:1524`); de tegel Verkoop op Geld zonder `alle` (`sales/schermen.js:1049`, `sales/schermen.js:1279-1288`); de sectie van de eigenaar met `alle=1` (`sectie/sectie.mjs:135`).
- **Routes, functie of taak:** `GET /api/facturenharvest` (`facturen.mjs:281`). Zonder `alle` roept de route de lezer `harvest` aan die de server meegeeft (`facturen.mjs:292-294`); die leest het archief `harvest_factuur` via `harvestUitArchief` vanaf 1 januari van twee jaar terug (`server.mjs:1757`, `harvest.mjs:211`). De omzetting per rij met `vanHarvest` (`facturen.mjs:297`, `financien/routes.mjs:27`).
- **Regels:**
  - Met `alle=1`: alle rijen van `harvest_factuur` behalve concepten (`draft`) en behalve nummers die ook als uitgegeven portaalfactuur bestaan; een betaling uit het portaal (`portaal_betaald_op`) maakt de stand `paid` en het open bedrag 0; per rij of hij verstuurd is (`ruw->>'sent_at'`) en of er een invulveld in onderwerp of notitie staat (`facturen.mjs:283-290`). `gelezen` is waar als er minstens één rij is (`facturen.mjs:290`).
  - Zonder `alle`: zonder lezer `gelezen: false` en een lege lijst (`facturen.mjs:292`); de lezer krijgt 4 seconden, daarna of bij een fout `gelezen: false` (`facturen.mjs:293-295`). Alleen stand `open` en `draft`; `draft` heet `concept`; een andere valuta dan EUR gaat mee (`facturen.mjs:296-300`).
  - Bedragen inclusief btw (`facturen.mjs:276`).
- **Gegevens:** leest `harvest_factuur`, `factuur`.
- **Toets:** `toets.mjs:663-679` (het archief als bron; een nummer dat ook in het portaal staat telt alleen daar); `toets.mjs:717`.
- **Zekerheid:** `[gecontroleerd]` voor de route; `harvestUitArchief` en `vanHarvest` zijn niet nagelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/facturenharvest'` | `facturen.mjs:281` |
| De lezer van de server | `server.mjs:1757` |
