# OFF-06 Wizard Nieuwe offerte met producten

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** in twee stappen een concept maken. Stap 1: klant, soort (kort, lang of Care), titel, kans en taal. Stap 2: producten uit de
  catalogus met foto en aantal; daarbij de keuze of het werk volgens de rekenregels erbij moet. Kiest de gebruiker Care, dan gaat hij naar de calculatie
  (OFF-09).
- **Stand in v1:** aan (`sales.mjs:962-978`, `sales/schermen.js:578-638`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:963`); de catalogus in stap 2 vraagt `product.lezen` (`sales/schermen.js:603`, `producten.mjs:274`).
- **Schermen:** `nieuweOfferte` in `sales/schermen.js:578`, geopend met de knop Offerte op de lijst (`sales/schermen.js:349`).
- **Routes, functie of taak:** `POST /api/offertewizard` (`sales.mjs:962`); die roept intern `POST /api/offerteconcept` aan (OFF-07,
  `sales.mjs:974`).
- **Regels:** soort alleen kort of lang (`sales.mjs:964`); 1 tot 20 producten, elk met code en een aantal van 1 tot 10.000, geen product
  twee keer (`sales.mjs:965-968`); alleen actieve producten (`sales.mjs:969-970`). De onderdelen zijn één per soort met de aantallen in de
  omschrijving (`offerte-regels.mjs:43-47`). De werkregel rekent de code uit het aantal camera's en servers, of uit de devicelicenties als er
  geen camera-hardware is, met uren per onderdeel, een opslag voor projectleiding en een vast uurtarief (`offerte-regels.mjs:23-41`,
  `offerte-regels.mjs:12`; waarden zijn prijsbeleid, niet overgenomen). Geen werkregel als het werk is uitgezet of als er een dienst tussen
  de producten zit (`sales.mjs:971`). Zonder scope maakt de server er een van de omschrijvingen (`sales.mjs:973`). Montage, retentie en de
  controle van de werkberekening komen in `open_punten`, met de waarschuwingen, hooguit twintig (`sales.mjs:975-976`,
  `offerte-regels.mjs:35-39`). Wat een camera, server, devicelicentie of failover is, komt uit `product.rol`; zonder rol een patroon op naam of
  code (`offerte-regels.mjs:13-19`).
- **Gegevens:** leest `product`; schrijft via OFF-07 `offerte` en eventueel `product`, `product_prijs`.
- **Toets:** `toets-offerte-uit-mail.mjs:159-169` (wizard en werkregel).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/offertewizard'` | `sales.mjs:962` |
| `werkUren`, `onderdelenVan`, `UURTARIEF_CENT` | `offerte-regels.mjs:23`, `offerte-regels.mjs:45`, `offerte-regels.mjs:12` |
| `nieuweOfferte` (scherm), `stap1`, `stap2` | `sales/schermen.js:578`, `sales/schermen.js:589`, `sales/schermen.js:601` |
