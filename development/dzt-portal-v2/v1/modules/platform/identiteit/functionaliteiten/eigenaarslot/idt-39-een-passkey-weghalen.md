# IDT-39 Een passkey weghalen

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar verwijdert een passkey uit de lijst.
- **Stand in v1:** de routes werken in elke stand (de routes kijken niet naar de stand, `eigenaarslot/slot.mjs:118-238`); de stand begint op `schaduw` (`migraties/1530-eigenaar-slot.sql:10`).
- **Wie:** alleen het account van de eigenaar via Access of de Google-login; lokaal, het agent-account, elk ander account en het adres `mijn.` krijgen 404 (`server.mjs:1517`). Daarnaast moet het toestel ontgrendeld zijn (`eigenaarslot/slot.mjs:228`).
- **Schermen:** de ontgrendelpagina, het deel open, de link Weghalen per passkey (`eigenaarslot/slot.js:28-32`).
- **Routes, functie of taak:** `POST /api/eigenaarslot/passkey/weg` (`eigenaarslot/slot.mjs:227-237`). De route loopt via `route` (`eigenaarslot/slot.mjs:240-245`) en de doorgang in `server.mjs:1516-1529`.
- **Regels:** Zonder ontgrendeling 403 (`eigenaarslot/slot.mjs:228`). Staat het slot aan, dan kan de laatste passkey niet weg: 409 (`eigenaarslot/slot.mjs:231`). Een onbekend id geeft 404 (`eigenaarslot/slot.mjs:232-233`). Audit `eigenaarslot.passkey_weg` zonder het id (`eigenaarslot/slot.mjs:234`). Het scherm vraagt niet om bevestiging (`eigenaarslot/slot.js:30`). De code-app is via het portaal niet te verwijderen of opnieuw in te stellen; dat gaat met het herstel op de pc (`eigenaarslot/slot.mjs:129`, IDT-40).
- **Gegevens:** schrijft `eigenaar_passkey` (verwijderen), `audit_event`.
- **Toets:** `eigenaarslot/toets.mjs:178-184` (de laatste passkey weghalen kan niet terwijl het slot aan staat).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST passkey/weg'` | `eigenaarslot/slot.mjs:227` |
