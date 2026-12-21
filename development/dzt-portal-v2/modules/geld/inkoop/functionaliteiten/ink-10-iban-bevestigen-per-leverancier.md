# INK-10 IBAN bevestigen per leverancier

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** het IBAN van een factuur wordt met één klik het bekende IBAN van de leverancier. Een factuur met een nieuw of afwijkend IBAN
  kan pas in een batch na zo'n bevestiging.
- **Stand in v1:** aan.
- **Wie:** `factuur.lezen` en `factuur.betaling` (`inkoop/inkoop.mjs:312`).
- **Schermen:** Geld › Inkoop, knop IBAN bevestigen bij `klaar` `iban_nieuw` of `iban_afwijkend`; bij afwijkend eerst een vraag om
  bevestiging ("Heb je het bij de leverancier gecontroleerd?") (`sales/schermen.js:1722-1728`, `sales/schermen.js:1757`).
- **Routes, functie of taak:** `POST /api/inkoop/:id/iban` (`inkoop/inkoop.mjs:311-320`).
- **Regels:**
  - De leverancier is de naam in kleine letters plus `@` plus het afzenderdomein (`LEV`); een nieuwe naam of een nieuw domein vraagt
    opnieuw bevestigen (`inkoop/inkoop.mjs:20-21`).
  - Het IBAN op de rij moet geldig zijn, anders 409 (`inkoop/inkoop.mjs:315`).
  - Het bekende IBAN en de tenaamstelling worden overschreven, met wie en wanneer (`inkoop/inkoop.mjs:316-317`).
  - Geen `row_version`: de route kijkt niet of de rij intussen veranderde `[gecontroleerd]` (`inkoop/inkoop.mjs:311-319`).
  - Audit `inkoop.iban` met alleen of er al een bekend IBAN was (`inkoop/inkoop.mjs:318`).
- **Gegevens:** leest `inkoopfactuur`; schrijft `inkoop_leverancier`.
- **Toets:** `inkoop/toets.mjs:323-334` (bevestigen, afwijkend later).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/inkoop/:id/iban'` | `inkoop/inkoop.mjs:311` |
| `LEV` | `inkoop/inkoop.mjs:21` |
| Knop IBAN bevestigen | `sales/schermen.js:1722` |
