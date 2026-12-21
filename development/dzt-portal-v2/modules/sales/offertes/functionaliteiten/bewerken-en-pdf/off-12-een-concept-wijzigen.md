# OFF-12 Een concept wijzigen

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de velden van een concept aanpassen: taal, datum, geldig tot, soort, titel, korte naam (rail), tagline, aanbevolen, raming,
  factuur aan, contactblok en de kop daarvan, onze referentie, scope, aanpak, regels met aantal en bedrag, btw, opmerkingen, waarschuwingen,
  verbodenlijst, kans en hoofdstukken. Het scherm toont netto, btw en totaal terwijl je typt.
- **Stand in v1:** aan (`sales.mjs:979-1029`). `[gecontroleerd]`.
- **Wie:** `offerte.schrijven` (`sales.mjs:980`); de verbodenlijst vervangen alleen met `tarief.lezen` (`sales.mjs:1004-1005`).
- **Schermen:** de blokken Document, Adressen, Scope, Aanpak, Specificatie en prijzen en Opmerkingen in `toonOfferte`
  (`sales/schermen.js:972-985`); knoppen Opslaan en Opslaan en PDF maken (`sales/schermen.js:897-900`).
- **Routes, functie of taak:** `PUT /api/offertes/:id` (`sales.mjs:979`).
- **Regels:** `row_version` is nodig en moet gelijk zijn aan die in de database, anders 409 (`sales.mjs:981`, `sales.mjs:984`). Geen import
  (`sales.mjs:983`) en alleen een concept (`sales.mjs:985`). Maximale lengtes per tekstveld (`sales.mjs:987-992`). Hooguit twintig regels;
  elke regel een omschrijving tot 500, een bedrag in hele centen als tekst en een aantal als tekst tot twintig tekens (`sales.mjs:993-1003`).
  Opmerkingen hooguit twintig, waarschuwingen tien, verboden vijftig (`sales.mjs:1006-1010`). Btw in basispunten van 0 tot 9999
  (`sales.mjs:1013`). Hoofdstukken worden gekeurd (OFF-13, `sales.mjs:1022`). Leeg verzoek geeft 400 (`sales.mjs:1024`). Elke wijziging hoogt
  `row_version` op en zet `gewijzigd`, waardoor de PDF niet meer bij de inhoud hoort (`sales.mjs:1025-1026`, `sales.mjs:225`). Audit
  `offerte.gewijzigd` met de veldnamen (`sales.mjs:1027`). Het scherm rekent de btw zelf voor de weergave, half van nul af
  (`sales/schermen.js:754-760`); boven drie regels meldt het "recept: liefst max ~3 regels" (`sales/schermen.js:759`).
- **Gegevens:** schrijft `offerte`; leest `deal` voor de kans.
- **Toets:** `toets.mjs:1412-1416` (versiecontrole, bedragen in centen), `toets.mjs:1465`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'PUT /api/offertes/:id'` | `sales.mjs:979` |
| `gegevens`, `opslaan`, `tekenTotaal`, `tekenRegels` | `sales/schermen.js:829`, `sales/schermen.js:844`, `sales/schermen.js:754`, `sales/schermen.js:761` |
