# FAC-04 Vrije factuur (vaste prijs of termijn)

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een conceptfactuur voor een klant zonder uren, met een of meer vrije regels of termijnregels (omschrijving en bedrag exclusief btw).
- **Stand in v1:** aan (`facturen.mjs:327-377`). `[gecontroleerd]`.
- **Wie:** `factuur.schrijven` (`facturen.mjs:328`).
- **Schermen:** knop plus Nieuwe factuur, keuze Vrije factuur (termijn of vaste prijs) (`sales/schermen.js:1511`); het venster met klant, omschrijving, bedrag en soort Termijn of Vrije regel (`sales/schermen.js:1893-1908`). Het scherm leest het bedrag als Nederlands bedrag naar centen (`sales/schermen.js:1900`, `sales/schermen.js:31`). Via Claude ook met de tool `factuur_concept_maken` (zie [koppelingen](../koppelingen.md)).
- **Routes, functie of taak:** `POST /api/facturen` met `klant_id` en `regels` (`facturen.mjs:327`, `facturen.mjs:333-334`, `facturen.mjs:374`); de keuring `vrijeRegel` (`facturen.mjs:201-205`).
- **Regels:**
  - Een vrije regel heeft een omschrijving van hooguit 500 tekens, een bron `vrij` of `termijn` en een bedrag als tekst in hele centen, hooguit twaalf cijfers, ook negatief (`facturen.mjs:202-204`).
  - De omschrijving van de factuur wordt ingekort tot 2000 tekens (`facturen.mjs:334`).
  - Zonder project moet `klant_id` een geldig id zijn (`facturen.mjs:350`); de klant moet bestaan (`facturen.mjs:355-356`).
  - Vrije regels en uren uit een project kunnen in hetzelfde verzoek (`facturen.mjs:326`, `facturen.mjs:374`).
  - Audit `factuur.concept` (`facturen.mjs:375`).
- **Gegevens:** schrijft `factuur`, `factuur_regel`; leest `klant`.
- **Toets:** `toets.mjs:816` (vaste prijs: een termijnregel); `urenmcp/toets.mjs:754` (concept via Claude, pro forma).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `vrijeRegel`, `vrijeFactuurVenster` | `facturen.mjs:201`, `sales/schermen.js:1893` |
