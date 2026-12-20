# SRV-14 Het tweede slot van de eigenaar aansluiten

**Module:** [server](../../server.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de server sluit het tweede slot van de eigenaar aan op elk verzoek: de ontgrendelpagina met haar routes, en de poort die bepaalt of het account van de eigenaar als eigenaar of als gewone medewerker verdergaat. Het slot zelf staat in `eigenaarslot/slot.mjs` (module identiteit).
- **Stand in v1:** `[onbekend]` in welke stand het slot staat (uit, schaduw of aan); `server.mjs` handelt `slot.dicht` en `slot.schaduw` af zoals `eigenaarSlot.poort` ze teruggeeft (`server.mjs:1530-1540`).
- **Wie:** alleen het account van de eigenaar, niet lokaal, niet de koppeling en niet op `KLANT` (`server.mjs:1517`).
- **Schermen:** `/slot` (`eigenaarslot/slot.html`) en `/eigenaarslot.js` (`server.mjs:1518-1519`).
- **Routes, functie of taak:** `SLOT_PAD` en `SLOT_ADRESSEN` (`server.mjs:318-319`); `maakEigenaarSlot` (`server.mjs:483`); de afhandeling (`server.mjs:1516-1540`). De routes onder `/api/eigenaarslot/…` gaan naar `eigenaarSlot.route` (`server.mjs:1527`).
- **Regels:**
  - Een pad uit `SLOT_PAD` geeft voor ieder ander 404 (`server.mjs:1517`).
  - Een POST vraagt de CSRF-controle; op paden die eindigen op `/ontgrendel` of `/codeapp/bevestig` geldt de limiet per IP met de sleutel `eigenaarslot <ip>`; de body mag 16.384 bytes zijn (`server.mjs:1521-1526`).
  - Met `slot.dicht` of `slot.schaduw` is een verzoek vrij als de host niet in `SLOT_ADRESSEN` staat (`PORTAAL`, `PUBLIEK`, `SALES`), of op het portaal in `portaalMag` staat, of een GET is op een statisch bestand dat geen `.html` is (`server.mjs:1532-1533`).
  - Niet vrij en `dicht`: een GET buiten `/api/` krijgt 401 met de ontgrendelpagina; anders 401 met `slot: 'dicht'` (`server.mjs:1535-1538`).
  - In de schaduw telt de server alleen en schrijft bij de eerste en daarna elke vijftigste keer een logregel met het getal (`server.mjs:484`, `server.mjs:1534`).
  - Daarna gaat het verzoek verder met `slot.ik` (`server.mjs:1539`).
  - Ook op de MCP-host wordt `poort` toegepast (`server.mjs:1301`).
- **Gegevens:** geen tabellen in `server.mjs`; de tabellen van het slot horen bij module identiteit.
- **Toets:** `eigenaarslot/toets.mjs` (in de keten, `package.json:18`; ook `npm run toets:eigenaarslot`, `package.json:49`).
- **Zekerheid:** `[gecontroleerd]` voor de aansluiting; `eigenaarslot/slot.mjs` is niet gelezen.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `SLOT_PAD`, `SLOT_ADRESSEN` | `server.mjs:318-319` |
| `eigenaarSlot` | `server.mjs:483` |
| Afhandeling | `server.mjs:1516-1540` |
