# IDT-38 Nieuwe herstelcodes maken

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar laat tien nieuwe herstelcodes maken. De oude vervallen. De codes zijn een keer te zien.
- **Stand in v1:** de routes werken in elke stand (de routes kijken niet naar de stand, `eigenaarslot/slot.mjs:118-238`); de stand begint op `schaduw` (`migraties/1530-eigenaar-slot.sql:10`).
- **Wie:** alleen het account van de eigenaar via Access of de Google-login; lokaal, het agent-account, elk ander account en het adres `mijn.` krijgen 404 (`server.mjs:1517`). Daarnaast moet het toestel ontgrendeld zijn (`eigenaarslot/slot.mjs:220`).
- **Schermen:** de ontgrendelpagina, het deel open, de knop Nieuwe herstelcodes; daarna het deel Je herstelcodes met de knop Ik heb ze bewaard (`eigenaarslot/slot.html:68-73`, `eigenaarslot/slot.html:85`, `eigenaarslot/slot.js:42-47`, `eigenaarslot/slot.js:103`).
- **Routes, functie of taak:** `POST /api/eigenaarslot/herstelcodes` (`eigenaarslot/slot.mjs:219-226`). De route loopt via `route` (`eigenaarslot/slot.mjs:240-245`) en de doorgang in `server.mjs:1516-1529`.
- **Regels:** Zonder ontgrendeling 403 (`eigenaarslot/slot.mjs:220`). Alle bestaande codes worden verwijderd en er komen tien nieuwe (`eigenaarslot/slot.mjs:87-92`). De codes gaan alleen in dit antwoord terug; in de database staat de SHA-256 (`eigenaarslot/slot.mjs:90`, `eigenaarslot/slot.mjs:224`). Audit `eigenaarslot.herstelcodes` (`eigenaarslot/slot.mjs:223`).
- **Gegevens:** schrijft `eigenaar_herstelcode`, `audit_event`.
- **Toets:** `eigenaarslot/toets.mjs:182-183` (zonder ontgrendeling 403; ontgrendeld tien codes); `eigenaarslot/toets.mjs:79` (alleen de hash in de database).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST herstelcodes'`, `herstelcodesMaken` | `eigenaarslot/slot.mjs:219`, `eigenaarslot/slot.mjs:87` |
