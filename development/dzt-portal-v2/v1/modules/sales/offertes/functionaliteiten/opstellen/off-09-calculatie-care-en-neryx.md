# OFF-09 Calculatie Care en NERYX

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een rekenscherm voor een Care- of NERYX-abonnement: pakket, looptijd, korting bij drie jaar, locaties, servers, camera's,
  Milestone-editie, modules en de aangenomen uren. Het toont bedrag per jaar, per maand, per server en per camera, de regels met berekening,
  wat wel en niet is inbegrepen en waarschuwingen. Met Maak offerteconcept wordt er een Care-offerte van gemaakt.
- **Stand in v1:** aan (`sales/schermen.js:641-723`, `rekenaar.js`). `[gecontroleerd]`.
- **Wie:** de knop op de lijst met `offerte.schrijven` (`sales/schermen.js:346`); het opstellen vraagt `offerte.schrijven`
  (`sales.mjs:884`). De interne kosten en marge staan alleen in beeld met `tarief.lezen` (`sales/schermen.js:642`, `sales/schermen.js:678`,
  `sales/schermen.js:713`).
- **Schermen:** `toonCalculatie` op `#calculatie` (`sales/schermen.js:641`); ook bereikbaar vanuit de wizard met soort Care
  (`sales/schermen.js:592`).
- **Routes, functie of taak:** `POST /api/offerteconcept` met `soort: 'care'` (`sales/schermen.js:699`, zie OFF-07); de rekensom in
  `Rekenaar.bereken` en `Rekenaar.offerteBody` (`rekenaar.js:56-129`, `rekenaar.js:138-155`).
- **Regels:** de rekensom draait in de browser in euro als drijvende komma; de offerte krijgt hele centen, half naar boven
  (`rekenaar.js:10`, `rekenaar.js:132`). Tarieven en uren staan als vaste waarden in `rekenaar.js:24-44` met een bron per tarief
  (`rekenaar.js:13-23`); waarden komen uit Strategie (B.2) en zijn niet overgenomen. NERYX Guardian los heeft geen werk en geen servicemodules
  (`rekenaar.js:59`, `rekenaar.js:66`, `rekenaar.js:76`). Combinaties die niet kunnen geven een waarschuwing, geen blokkade
  (`rekenaar.js:76`, `rekenaar.js:82`, `rekenaar.js:86`, `rekenaar.js:89-91`). De korting is in het scherm begrensd op vijftig procent
  (`sales/schermen.js:661`). De offerte krijgt hooguit drie onderdelen als dienst met vaste verkoopprijs, zonder inkoop of interne kostprijs,
  en zonder de standaard garantietekst (`rekenaar.js:134-154`).
- **Gegevens:** schrijft via OFF-07 `offerte`.
- **Toets:** `rekenaar-toets.mjs`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `bereken`, `offerteBody`, `STANDAARD_TARIEVEN`, `BRONNEN` | `rekenaar.js:56`, `rekenaar.js:138`, `rekenaar.js:24`, `rekenaar.js:13` |
| `toonCalculatie`, `maak` | `sales/schermen.js:641`, `sales/schermen.js:694` |
