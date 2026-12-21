# INK-09 Aanvullen: de betaalgegevens

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in het venster Aanvullen vult de eigenaar factuurnummer, totaal incl. btw, factuurdatum, vervaldatum, creditnota,
  betaalwijze, op wiens naam, IBAN, tenaamstelling, betalingskenmerk en project in.
- **Stand in v1:** aan.
- **Wie:** `factuur.lezen` en `factuur.betaling` (`inkoop/inkoop.mjs:288`).
- **Schermen:** Geld › Inkoop, knop Aanvullen bij een rij die niet betaald is (`sales/schermen.js:1751`); venster `inkoopVenster`
  (`sales/schermen.js:1643-1675`).
- **Routes, functie of taak:** `POST /api/inkoop/:id/velden` (`inkoop/inkoop.mjs:287-309`); het project gaat daarna apart via
  `POST /api/inkoopproject` (INK-18; `sales/schermen.js:1663`).
- **Regels:**
  - `row_version` is verplicht en moet gelijk zijn, anders 409 (`inkoop/inkoop.mjs:289`, `inkoop/inkoop.mjs:304-306`).
  - Alle velden worden overschreven; een leeg veld wordt leeg (`inkoop/inkoop.mjs:290-293`, `inkoop/inkoop.mjs:302-303`).
  - Grenzen: factuurnummer hooguit 35 tekens; datums als JJJJ-MM-DD; bedrag in centen zonder minteken, 1 tot 15 cijfers; IBAN met een
    geldig controlegetal (mod 97); tenaamstelling hooguit 70, kenmerk hooguit 140 tekens; betaalwijze uit `BETAALWIJZEN`; entiteit uit
    `ENTITEITEN`, standaard `dzt` (`inkoop/inkoop.mjs:294-301`, `inkoop/inkoop.mjs:17`).
  - Een schaduwrij kan niet (`inkoop/inkoop.mjs:304`).
  - Het scherm zet een bedrag om naar centen en weigert een minteken; het factuurnummer wordt voorgesteld uit het onderwerp als het
    veld leeg is (`sales/schermen.js:1646`, `sales/schermen.js:1658-1659`).
  - Audit `inkoop.velden` zonder details (`inkoop/inkoop.mjs:307`).
- **Gegevens:** schrijft `inkoopfactuur`.
- **Toets:** `inkoop/toets.mjs:308-335` (betaalgegevens).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/inkoop/:id/velden'` | `inkoop/inkoop.mjs:287` |
| `inkoopVenster` | `sales/schermen.js:1643` |
| `ibanGeldig`, `normIban` | `inkoop/batch.mjs:9-19` |
