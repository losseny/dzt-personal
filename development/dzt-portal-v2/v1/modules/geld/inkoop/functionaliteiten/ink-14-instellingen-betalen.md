# INK-14 Instellingen betalen: eigen IBAN en maximum

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de eigenaar zet het eigen IBAN waar de batches van gaan en een maximum per batchbestand. In hetzelfde venster staat de
  schakelaar van de Exact-mail (INK-15).
- **Stand in v1:** aan.
- **Wie:** `factuur.lezen` en `factuur.betaling` (`inkoop/inkoop.mjs:323`).
- **Schermen:** Geld › Inkoop, knop Instellingen betalen; venster `betaalInstellingVenster` (`sales/schermen.js:1676-1700`,
  `sales/schermen.js:1803`). Het venster toont alleen het IBAN van de eerste entiteit (`sales/schermen.js:1679`, `sales/schermen.js:1692`).
- **Routes, functie of taak:** `POST /api/inkoopbetalen` (`inkoop/inkoop.mjs:322-335`); `betaalInstelling` (`inkoop/inkoop.mjs:37-45`).
- **Regels:**
  - Per entiteit uit `ENTITEITEN` een IBAN of leeg; een ingevuld IBAN moet een geldig controlegetal hebben, anders 400
    (`inkoop/inkoop.mjs:325-329`).
  - Maximum in centen, 1 tot 15 cijfers, of leeg (`inkoop/inkoop.mjs:330-331`).
  - De hele waarde van `instelling` `inkoop_betalen` wordt vervangen (`inkoop/inkoop.mjs:332`). Een entiteit die niet in het verzoek
    staat, krijgt een leeg IBAN `[gecontroleerd]` (`inkoop/inkoop.mjs:325-328`).
  - Lezen: staat er geen IBAN voor de eerste entiteit, dan het geldige IBAN uit `instelling` `bedrijf` met `bron`
    `bedrijfsgegevens` (`inkoop/inkoop.mjs:39-43`). Het scherm zegt dan dat het uit de bedrijfsgegevens komt (`sales/schermen.js:1693`).
  - Het scherm zet een bedrag om naar centen en weigert een minteken (`sales/schermen.js:1683-1684`).
  - Audit `inkoop.betalen` zonder details (`inkoop/inkoop.mjs:333`).
- **Gegevens:** leest en schrijft `instelling` (`inkoop_betalen`); leest `instelling` (`bedrijf`).
- **Toets:** `inkoop/toets.mjs:343-349`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/inkoopbetalen'` | `inkoop/inkoop.mjs:322` |
| `betaalInstelling` | `inkoop/inkoop.mjs:37` |
| `betaalInstellingVenster` | `sales/schermen.js:1676` |
