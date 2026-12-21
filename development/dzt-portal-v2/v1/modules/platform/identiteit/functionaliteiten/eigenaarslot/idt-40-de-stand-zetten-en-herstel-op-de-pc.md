# IDT-40 De stand zetten en herstel op de pc

**Module:** [Identiteit](../../identiteit.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de stand van het slot (uit, schaduw, aan) wordt alleen gezet met een commando op de machine waar de server draait. Hetzelfde commando toont de stand en doet het herstel: alle factoren weg.
- **Stand in v1:** aan als commando; er is geen route voor (`eigenaarslot/slot.mjs:250`).
- **Wie:** wie op de machine het script draait met de database-rol van de eigenaar van de tabellen (`scripts/eigenaar-slot.mjs:1`, `scripts/eigenaar-slot.mjs:14`).
- **Schermen:** geen scherm; uitvoer op de opdrachtregel (`scripts/eigenaar-slot.mjs:22-26`).
- **Routes, functie of taak:** `zetStand` (`eigenaarslot/slot.mjs:251-257`) en `herstel` (`eigenaarslot/slot.mjs:258-263`), aangeroepen door `scripts/eigenaar-slot.mjs` (module uitrol-en-bewaking).
- **Regels:** De stand moet `uit`, `schaduw` of `aan` zijn (`eigenaarslot/slot.mjs:252`). `aan` kan alleen met een code-app en minstens een passkey, anders 409 (`eigenaarslot/slot.mjs:253-254`). De database-rol van de app heeft geen recht om de kolom `stand` te wijzigen (`migraties/1530-eigenaar-slot.sql:44-48`). Een nieuwe stand geldt binnen 5 seconden door de bewaartijd in het geheugen (`eigenaarslot/slot.mjs:52`, `scripts/eigenaar-slot.mjs:6`). Herstel wist het geheim van de code-app, `webauthn_id`, de teller van foute pogingen, alle passkeys, herstelcodes en ontgrendelingen; de stand `aan` wordt `schaduw` (`eigenaarslot/slot.mjs:260-262`). Het script toont de stand, of er een code-app is, het aantal herstelcodes, het aantal open toestellen en de passkeys met naam en tijden, nooit een geheim (`scripts/eigenaar-slot.mjs:18-25`). Deze twee functies schrijven geen audit (`eigenaarslot/slot.mjs:251-263`).
- **Gegevens:** schrijft `eigenaar_slot`, `eigenaar_passkey`, `eigenaar_herstelcode`, `eigenaar_ontgrendeling`.
- **Toets:** `eigenaarslot/toets.mjs:115-118` (aan alleen met het commando; de app kan de stand niet zetten), `eigenaarslot/toets.mjs:190-198` (herstel: alles weg, aan wordt schaduw).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `zetStand`, `herstel` | `eigenaarslot/slot.mjs:251`, `eigenaarslot/slot.mjs:258` |
| Het script | `scripts/eigenaar-slot.mjs:10-29` |
| De rechten in de database | `migraties/1530-eigenaar-slot.sql:44-48` |
