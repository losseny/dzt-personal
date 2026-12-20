# RIT-22 Ritten vanzelf aan een Amex-afschrijving koppelen

**Module:** [Ritten en reiskosten](../../ritten-en-reiskosten.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een rit of bon "betaald met Amex" krijgt vanzelf de afschrijving met hetzelfde bedrag in de dagen eromheen, als er precies één zo'n afschrijving vrij is. Anders blijft hij open voor handwerk (RIT-23).
- **Stand in v1:** aan; geen flag (`ritten.mjs:124-141`).
- **Wie:** geen eigen recht; loopt mee met het schrijven van een rit en met de import.
- **Schermen:** geen scherm; het resultaat staat in het overzicht als gevonden of niet gevonden (`ritten/schermen.js:132-133`).
- **Routes, functie of taak:** `koppelAmex(c, ritId)` (`ritten.mjs:129`); aangeroepen in `POST /api/ritten` (`ritten.mjs:218`), `PUT /api/ritten/:id` (`ritten.mjs:230`), de correctie (`ritten.mjs:241`), `POST /api/amexinvoer` voor alles (`ritten.mjs:407`) en in `declaraties.mjs:10` (import; module Declaraties).
- **Regels:**
  - Open: ritten met betaald `amex`, een bedrag en nog geen koppeling; bonnen met betaald `amex` en nog geen koppeling (alleen bij een ronde voor alles) (`ritten.mjs:130-133`).
  - Kandidaat: een afschrijving met hetzelfde bedrag, van drie dagen voor tot zeven dagen na de datum van de rit, die nog aan geen rit en geen bon hangt (`ritten.mjs:128`, `ritten.mjs:136-137`).
  - Alleen bij precies één kandidaat wordt gekoppeld (`ritten.mjs:137-138`).
  - Een afschrijving hangt aan hooguit één rit (`migraties/017-ritten-export-factuur-amex.sql:60`).
- **Gegevens:** leest `amex_transactie`, `rit`, `declaratie`; schrijft `rit.amex_id`, `declaratie.amex_id`.
- **Toets:** `toets.mjs:2130-2138`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `koppelAmex`, `AMEX_VRIJ` | `ritten.mjs:129`, `ritten.mjs:128` |
