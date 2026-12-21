# BNK-05 Een sterke match vanzelf op betaald bij de import

**Module:** [Bank en AMEX](../bank-en-amex.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij het inlezen van een bankafschrift zet het portaal een factuur zelf op betaald als factuurnummer en bedrag precies één factuur aanwijzen.
- **Stand in v1:** aan, alleen als de inlezer `factuur.betaling` heeft (`bank.mjs:241`).
- **Wie:** de inlezer met `bank.import` en `factuur.betaling`.
- **Schermen:** geen eigen scherm; de melding na het inlezen noemt de facturen (`sales/schermen.js:1010`).
- **Routes, functie of taak:** `koppelSterk` (`bank.mjs:203-211`), in `POST /api/bankinvoer` (`bank.mjs:241`).
- **Regels:**
  - Alleen bijschrijvingen die deze import nieuw binnenbracht (`bank.mjs:204`). Wie een factuur bij de factuur terugzet naar niet betaald, krijgt hem bij een volgende import niet vanzelf terug (commentaar `bank.mjs:201-202`).
  - Precies één kandidaat met de reden "factuurnummer en bedrag" en een boekdatum op of na de factuurdatum (`bank.mjs:204-205`).
  - Wijzen meer bijschrijvingen naar dezelfde factuur, dan geen van alle (`bank.mjs:206-209`).
  - Verder als BNK-04; de notitie begint met "automatisch: " en de audit is `bank.autogekoppeld` (`bank.mjs:195-196`).
- **Gegevens:** schrijft `bank_transactie`, `factuur`.
- **Toets:** `toets.mjs:772`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `koppelSterk` | `bank.mjs:203` |
