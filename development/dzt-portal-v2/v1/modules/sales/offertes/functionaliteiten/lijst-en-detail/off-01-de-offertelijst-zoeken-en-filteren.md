# OFF-01 De offertelijst: zoeken en filteren

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de lijst van alle offertes met nummer, titel, klant, kans, status en netto bedrag; zoeken op nummer, titel, klant of kans,
  filteren op status en op klant. Met `offerte.schrijven` is het statuslabel een knop met een keuzemenu (zie OFF-18) en staan de knoppen
  Calculatie Care/Neryx, Importeren, Lessen en Nieuwe offerte erboven.
- **Stand in v1:** aan; geen flag in de route (`sales.mjs:676-687`). `[gecontroleerd]`.
- **Wie:** `offerte.lezen` (`sales.mjs:677`). Op het portaal met alleen `offerte.lezen`: de lijst zonder concepten (`sales.mjs:679-682`,
  `server.mjs:314`, `server.mjs:1552`).
- **Schermen:** `toonOffertes` in `sales/schermen.js:294-353`, in Command `#offertes` en op het portaal `/sales#offertes`.
- **Routes, functie of taak:** `GET /api/offertes` (`sales.mjs:676`); de keuzelijst van kansen komt uit `GET /api/notiondeals`
  (`sales/schermen.js:296`, route in `koppeling.mjs:160`).
- **Regels:** sorteren op datum aflopend, dan id (`sales.mjs:682`). Een import zonder regels heeft geen bedrag: `netto_cent` is null en het
  scherm toont "zie PDF" (`sales.mjs:190`, `sales.mjs:684`, `sales/schermen.js:285`). Per rij komt mee of het een Care-offerte is
  (`sales.mjs:685`, `sales.mjs:233`). Zoeken en filteren gebeurt in de browser zonder hoofdletters en accenten (`sales/schermen.js:288`,
  `sales/schermen.js:322-325`); zoekterm en filters staan in het adres (`sales/schermen.js:321`). De statuschips tonen een telling per status
  (`sales/schermen.js:326-330`). Weigert de server een statuswissel, dan blijft de oude status en staat de melding bij de rij
  (`sales/schermen.js:309-319`).
- **Gegevens:** leest `offerte`, `klant`.
- **Toets:** `toets.mjs:355` (rechten per rol), `toets-offerteimport.mjs` (blok "lijst en profiel", regel 272).
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/offertes'` | `sales.mjs:676` |
| `toonOffertes`, `teken`, `statusKnop` | `sales/schermen.js:294`, `sales/schermen.js:320`, `sales/schermen.js:311` |
| `totalenOfNiets`, `isCareOfferte` | `sales.mjs:190`, `sales.mjs:233` |
