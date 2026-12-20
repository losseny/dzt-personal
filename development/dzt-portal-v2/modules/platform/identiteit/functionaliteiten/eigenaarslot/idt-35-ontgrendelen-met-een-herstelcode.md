# IDT-35 Ontgrendelen met een herstelcode

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar ontgrendelt met een van zijn herstelcodes als de passkey en de code-app er niet zijn. Elke code werkt een keer.
- **Stand in v1:** de routes werken in elke stand (de routes kijken niet naar de stand, `eigenaarslot/slot.mjs:118-238`); de stand begint op `schaduw` (`migraties/1530-eigenaar-slot.sql:10`).
- **Wie:** alleen het account van de eigenaar via Access of de Google-login; lokaal, het agent-account, elk ander account en het adres `mijn.` krijgen 404 (`server.mjs:1517`).
- **Schermen:** de ontgrendelpagina, de link Gebruik een herstelcode en het veld Herstelcode (`eigenaarslot/slot.html:48-50`, `eigenaarslot/slot.js:59-64`).
- **Routes, functie of taak:** `POST /api/eigenaarslot/ontgrendel` met `herstel` (`eigenaarslot/slot.mjs:200-202`). De route loopt via `route` (`eigenaarslot/slot.mjs:240-245`) en de doorgang in `server.mjs:1516-1529`.
- **Regels:** De code wordt genormaliseerd met `normHerstel` uit `klantportaal/login.mjs` en op zijn SHA-256 gezocht tussen de ongebruikte codes; de rij krijgt `gebruikt` (`eigenaarslot/slot.mjs:201`). De code telt alleen als hij genormaliseerd 16 tekens heeft en precies een rij is geraakt (`eigenaarslot/slot.mjs:202`). Een herstelcode bestaat uit 16 tekens uit `HC_TEKENS` in groepen van vier met een streepje (`eigenaarslot/slot.mjs:34`, `eigenaarslot/slot.mjs:37`). In de database staat alleen de SHA-256 (`eigenaarslot/slot.mjs:90`). Audit `eigenaarslot.ontgrendeld` met `via: herstelcode` (`eigenaarslot/slot.mjs:208`).
- **Gegevens:** schrijft `eigenaar_herstelcode` (`gebruikt`), `eigenaar_slot`, `eigenaar_ontgrendeling`, `audit_event`.
- **Toets:** `eigenaarslot/toets.mjs:163-168` (een herstelcode werkt een keer).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De tak herstel in `'POST ontgrendel'` | `eigenaarslot/slot.mjs:200` |
| `maakHerstelcode`, `herstelcodesMaken` | `eigenaarslot/slot.mjs:37`, `eigenaarslot/slot.mjs:87` |
