# KPO-15 Invoices: facturen en creditnota's met de PDF

**Module:** [Klantportaal](../../klantportaal.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de uitgegeven facturen en creditnota's uit DZT met nummer, omschrijving, datum, vervaldatum, bedrag incl. btw, stand (Paid, Open, Overdue, Credited, Credit note) en de PDF; bovenaan het totaal dat open staat.
- **Stand in v1:** aan, achter de flag `klantportaal`.
- **Wie:** alleen de klant zelf en de eigenaar; een meekijker krijgt een lege lijst en 404 op de PDF (`klantportaal/routes.mjs:204`, `klantportaal/routes.mjs:305`, `klantportaal/routes.mjs:453`).
- **Schermen:** `/mijn#invoices` (`klantportaal/scherm.js:473-484`); de melding over de vervaldatum op Overview (`klantportaal/scherm.js:276`, `klantportaal/scherm.js:284-285`).
- **Routes, functie of taak:** `GET /api/mijn`, deel facturen (`klantportaal/routes.mjs:305-308`); `GET /api/mijnfactuur/:id` (`klantportaal/routes.mjs:452-459`).
- **Regels:** alleen `status = 'uitgegeven'`, hooguit 60, nooit een concept (`klantportaal/routes.mjs:303-307`). Het totaal komt uit de snapshot van de factuur; wat open staat uit `OPEN_CENT` van `bank.mjs`, alleen voor een factuur die niet betaald is en nooit onder nul (`klantportaal/routes.mjs:18`, `klantportaal/routes.mjs:306-308`). De PDF alleen van een uitgegeven factuur van deze klant met PDF; niet bij alleen offertes (`klantportaal/routes.mjs:455-456`). Facturen uit Harvest staan er volgens het commentaar niet in (`klantportaal/routes.mjs:303`).
- **Gegevens:** leest `factuur`.
- **Toets:** `klantportaal/toets.mjs:307`, `klantportaal/toets.mjs:317`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/mijnfactuur/:id'` | `klantportaal/routes.mjs:452` |
| `facturen` | `klantportaal/scherm.js:473` |
