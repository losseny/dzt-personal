# IDT-36 Blokkade na foute pogingen

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** na vijf foute pogingen om te ontgrendelen gaat het slot een kwartier dicht, ook voor een goede code.
- **Stand in v1:** de routes werken in elke stand (de routes kijken niet naar de stand, `eigenaarslot/slot.mjs:118-238`); de stand begint op `schaduw` (`migraties/1530-eigenaar-slot.sql:10`).
- **Wie:** geldt voor elke poging op het account van de eigenaar.
- **Schermen:** de ontgrendelpagina toont de melding van de server (`eigenaarslot/slot.js:11`, `eigenaarslot/slot.js:17`).
- **Routes, functie of taak:** geen eigen route; `poging` (`eigenaarslot/slot.mjs:104-107`), aangeroepen in `POST /api/eigenaarslot/ontgrendel` (`eigenaarslot/slot.mjs:207`); de controle in `eigenaarslot/slot.mjs:188-189`.
- **Regels:** Een foute poging verhoogt `mislukt`; bij vijf of meer (`MAX_MIS`, `eigenaarslot/slot.mjs:34`) wordt `slot_tot` 15 minuten vooruit gezet (`eigenaarslot/slot.mjs:106`). Zolang `slot_tot` in de toekomst ligt, geeft ontgrendelen 429 voor elke factor (`eigenaarslot/slot.mjs:188-189`). Een goede poging zet `mislukt` op 0 en maakt `slot_tot` leeg (`eigenaarslot/slot.mjs:105`). `mislukt` gaat alleen bij een goede poging terug naar 0, niet bij het verlopen van `slot_tot` (`eigenaarslot/slot.mjs:105-106`). Een foute poging wordt vastgelegd voor de fout 401 naar de gebruiker gaat: de transactie eindigt zonder fout en de 401 volgt daarna (`eigenaarslot/slot.mjs:209-211`). Audit `eigenaarslot.fout` zonder details (`eigenaarslot/slot.mjs:208`). Een foute code bij `codeapp/bevestig` telt niet mee in `mislukt` (`eigenaarslot/slot.mjs:142-143`). Daarnaast geldt de limiet per IP van IDT-09 (`server.mjs:1524`).
- **Gegevens:** schrijft `eigenaar_slot` (`mislukt`, `slot_tot`), `audit_event`.
- **Toets:** `eigenaarslot/toets.mjs:169-177` (vijf keer fout is een kwartier dicht, ook voor een goede code).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `poging`, `MAX_MIS` | `eigenaarslot/slot.mjs:104`, `eigenaarslot/slot.mjs:34` |
| De controle `op_slot` | `eigenaarslot/slot.mjs:188-189` |
