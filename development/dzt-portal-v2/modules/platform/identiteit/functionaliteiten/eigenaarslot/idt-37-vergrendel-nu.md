# IDT-37 Vergrendel nu

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar sluit het slot op dit toestel en dit adres voor de vervaltijd.
- **Stand in v1:** de routes werken in elke stand (de routes kijken niet naar de stand, `eigenaarslot/slot.mjs:118-238`); de stand begint op `schaduw` (`migraties/1530-eigenaar-slot.sql:10`).
- **Wie:** alleen het account van de eigenaar via Access of de Google-login; lokaal, het agent-account, elk ander account en het adres `mijn.` krijgen 404 (`server.mjs:1517`).
- **Schermen:** de ontgrendelpagina, het deel open, de knop Vergrendel nu (`eigenaarslot/slot.html:86`, `eigenaarslot/slot.js:104`).
- **Routes, functie of taak:** `POST /api/eigenaarslot/vergrendel` (`eigenaarslot/slot.mjs:213-218`). De route loopt via `route` (`eigenaarslot/slot.mjs:240-245`) en de doorgang in `server.mjs:1516-1529`.
- **Regels:** Alleen de ontgrendeling van het cookie van deze aanvraag wordt verwijderd (`eigenaarslot/slot.mjs:214-215`); het cookie wordt gewist (`eigenaarslot/slot.mjs:217`). Ontgrendelingen op andere toestellen of adressen blijven staan. Audit `eigenaarslot.vergrendeld` (`eigenaarslot/slot.mjs:216`). De route vraagt geen ontgrendeling.
- **Gegevens:** schrijft `eigenaar_ontgrendeling` (verwijderen), `audit_event`.
- **Toets:** geen toets op deze route gevonden in de gelezen regels van `eigenaarslot/toets.mjs`.
- **Zekerheid:** `[gecontroleerd]` voor de code; de dekking in de toets is `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST vergrendel'` | `eigenaarslot/slot.mjs:213` |
