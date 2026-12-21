# IDT-30 De status van het slot lezen

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de pagina vraagt de stand van het slot op: of dit toestel ontgrendeld is en tot wanneer, welke factoren er zijn en of inschrijven mag.
- **Stand in v1:** de routes werken in elke stand (de routes kijken niet naar de stand, `eigenaarslot/slot.mjs:118-238`); de stand begint op `schaduw` (`migraties/1530-eigenaar-slot.sql:10`).
- **Wie:** alleen het account van de eigenaar via Access of de Google-login; lokaal, het agent-account, elk ander account en het adres `mijn.` krijgen 404 (`server.mjs:1517`).
- **Schermen:** de ontgrendelpagina (`eigenaarslot/slot.js:24`).
- **Routes, functie of taak:** `GET /api/eigenaarslot/status` (`eigenaarslot/slot.mjs:119-124`). De route loopt via `route` (`eigenaarslot/slot.mjs:240-245`) en de doorgang in `server.mjs:1516-1529`.
- **Regels:** Het antwoord bevat `stand`, `open`, `verloopt`, `codeapp`, het aantal ongebruikte `herstelcodes`, de lijst `passkeys` met `id`, `naam`, `gemaakt` en `laatst`, `mag_inschrijven` en `passkey_hier` (`eigenaarslot/slot.mjs:121-123`). `mag_inschrijven` is waar als het toestel ontgrendeld is of als er nog geen code-app en geen passkey is (`eigenaarslot/slot.mjs:123`). `passkey_hier` is waar als de host eindigt op het domein in `RP_ID` (`eigenaarslot/slot.mjs:28`, `eigenaarslot/slot.mjs:38`, `eigenaarslot/slot.mjs:123`). De route vraagt geen ontgrendeling (`eigenaarslot/slot.mjs:119-124`).
- **Gegevens:** leest `eigenaar_slot`, `eigenaar_passkey`, `eigenaar_herstelcode`, `eigenaar_ontgrendeling`.
- **Toets:** `eigenaarslot/toets.mjs:56-58` (alleen zijn account via Access kent de routes).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET status'` | `eigenaarslot/slot.mjs:119` |
| `factoren` | `eigenaarslot/slot.mjs:85` |
