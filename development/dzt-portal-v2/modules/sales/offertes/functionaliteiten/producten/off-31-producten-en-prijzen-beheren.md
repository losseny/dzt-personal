# OFF-31 Producten en prijzen beheren

**Module:** [Offertes](../../offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** een product toevoegen (code, naam, fabrikant, soort, rol, eenheid), wijzigen (naam, fabrikant, notitie, eenheid, actief, rol,
  kenmerken, eigen prijsregel of opslag) en een prijs toevoegen (inkoop, vaste verkoop of MSRP, valuta, geldig vanaf en tot, staffel,
  leverancier, bron). Een prijs wordt nooit overschreven: elke prijs is een nieuwe rij. Daarnaast vult het opstellen van een offerte de
  catalogus aan als een product nieuw is of een andere prijs heeft (`vulAan`).
- **Stand in v1:** aan (`producten.mjs:294-347`, `producten.mjs:193-206`). `[gecontroleerd]`.
- **Wie:** `product.schrijven` (`producten.mjs:265`). Eigen opslag en prijsregel alleen met `tarief.schrijven` (`producten.mjs:310`). Een vaste
  verkoopprijs op hardware of licentie, of een inkoop wissen, alleen met `tarief.schrijven` (`producten.mjs:336`).
- **Schermen:** formulier Product toevoegen in `toonProducten` (`app.js:2655-2670`); `productVenster` met Nieuwe prijs, Actief en Rol,
  prijsregel en kenmerken (`app.js:2785-2841`).
- **Routes, functie of taak:** `POST /api/producten` (`producten.mjs:294`), `PUT /api/producten/:id` (`producten.mjs:306`),
  `POST /api/producten/:id/prijs` (`producten.mjs:329`); `prijsRij` (`producten.mjs:45-55`), `vulAan` (`producten.mjs:193`).
- **Regels:** code 2 tot 40 tekens uit letters, cijfers en `. _ / + -`; naam en soort hardware, licentie of dienst nodig; een rol moet bij de
  soort passen (`producten.mjs:296-299`, `producten.mjs:315`). Opslag 100 tot 300 (`producten.mjs:311`). Kenmerken hooguit dertig, naam in
  kleine letters, waarde tekst tot 300, getal of ja/nee (`producten.mjs:270-271`, `producten.mjs:312`). Een prijs: minstens één bedrag in hele
  centen; een dienst heeft geen inkoop; bron nodig; ingangsdatum nodig, geldig tot daarna; valuta drie hoofdletters; staffel vanaf 1 tot
  100.000; leverancier tot 100 tekens (`producten.mjs:333-342`). Wat niet is meegegeven komt van de vorige rij met hetzelfde minimum en
  dezelfde valuta; `null` haalt een veld weg (`producten.mjs:41-55`). De database staat op `product_prijs` alleen toevoegen toe
  (`migraties/013-producten.sql:29`, `migraties/013-producten.sql:34-39`). `vulAan` doet niets zonder aanvullingen en vraagt anders
  `product.schrijven` (`producten.mjs:194-195`). Audit `product.aangemaakt`, `product.gewijzigd`, `product.prijs` (`producten.mjs:302`,
  `producten.mjs:324`, `producten.mjs:345`, `producten.mjs:200`, `producten.mjs:204`). Actief uit betekent: niet meer te kiezen in offertes
  (`app.js:2834`, `sales.mjs:969`, `producten.mjs:122`).
- **Gegevens:** schrijft `product`, `product_prijs`; leest `product_rol`, `prijsregel`.
- **Toets:** `toets.mjs:1607`, `toets.mjs:1682`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'POST /api/producten'`, `'PUT /api/producten/:id'`, `'POST /api/producten/:id/prijs'` | `producten.mjs:294`, `producten.mjs:306`, `producten.mjs:329` |
| `prijsRij`, `vulAan`, `codeUitNaam` | `producten.mjs:45`, `producten.mjs:193`, `producten.mjs:37` |
| `productVenster`, `bewaarProduct` | `app.js:2785`, `app.js:2801` |
