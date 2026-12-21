# INK-15 De Exact-mail aan- of uitzetten

**Module:** [Inkoop](../inkoop.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de schakelaar die bepaalt of een betaalde inkoopfactuur echt naar Exact gaat (INK-16) of alleen in de schaduw wordt
  vastgelegd.
- **Stand in v1:** aan kan pas als het adres gezet is (INK-21); zonder adres 409 (`inkoop/inkoop.mjs:280`). Het commando dat het adres
  zet, zet de schakelaar bij de eerste keer op uit (`inkoop/exact.mjs:238`).
- **Wie:** `factuur.lezen` en `factuur.betaling` (`inkoop/inkoop.mjs:278`).
- **Schermen:** Geld › Inkoop › Instellingen betalen, vinkje "Betaald = vanzelf naar het inkoopadres van Exact"; zonder adres
  uitgeschakeld met de tekst dat het adres nog niet gezet is (`sales/schermen.js:1678`, `sales/schermen.js:1687`,
  `sales/schermen.js:1696-1698`).
- **Routes, functie of taak:** `POST /api/inkoopexact` (`inkoop/inkoop.mjs:277-285`); `exactInstelling` (`inkoop/exact.mjs:28-31`).
- **Regels:**
  - `aan` moet een boolean zijn (`inkoop/inkoop.mjs:279`).
  - Alleen `aan` wordt in `instelling` `inkoop_exact` bijgewerkt; het adres blijft staan (`inkoop/inkoop.mjs:281-282`).
  - Het adres telt alleen als het past op een adres op het domein `inkoop.exactonline.nl` of `.be` (`inkoop/exact.mjs:25-30`).
  - Audit `inkoop.exact` met de nieuwe stand (`inkoop/inkoop.mjs:283`).
- **Gegevens:** leest en schrijft `instelling` (`inkoop_exact`).
- **Toets:** `inkoop/toets.mjs:412-416`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/inkoopexact'` | `inkoop/inkoop.mjs:277` |
| `exactInstelling`, `isExactAdres` | `inkoop/exact.mjs:26-31` |
