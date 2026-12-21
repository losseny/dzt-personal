# Offertes: toetsen

**Module:** [Offertes](offertes.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

In de keten betekent: genoemd in het script `toets:keten` (`package.json:18`). Gelezen zijn de koppen van de blokken, niet elke bewering.

| Toetsbestand | In de keten | Wat het dekt |
|---|---|---|
| `toets.mjs` (deel) | ja | Rechten per rol op `GET/POST /api/offertes` (`toets.mjs:355-356`); FUND-07: offertes, onveranderlijke versies, centen, statusovergangen, akkoord alleen de eigenaar, project op vaste prijs, betalingsschema (`toets.mjs:1403-1505`); de echte kit één keer (`toets.mjs:1476-1485`); Module 5B opstellen (`toets.mjs:1572`); productdatabase (`toets.mjs:1607`); prijsregels, rol, MSRP, staffel en geldslot (`toets.mjs:1682`); leveranciers (`toets.mjs:1764`); offerte als concept in Gmail (`toets.mjs:1795`); invoer uit `sales/schermen.js` (`toets.mjs:2988`); Care-contract bij akkoord (`toets.mjs:3047`) |
| `toets-offerteimport.mjs` | ja | De lezer, voorbeeld schrijft niets, import als concept en als verstuurd, dubbel en nieuwe versie, de OF-reeks, lijst, automatisch koppelen, Wijzig en Verwijder, nieuwe versie met HTML, hoofdstukken en bewerkbaar maken, raming en beelden, de MCP-tool `offerte_importeren`, Harvest-estimate (`toets-offerteimport.mjs:73-525`) |
| `toets-offerte-uit-mail.mjs` | ja | Notion naar product (puur), het voorstel keuren (puur), tegen de database: beginstand van het beleid, opstellen met prijsregels, wizard, lessen, review, lange offerte met tekeningen, `syncNotionProducten` (`toets-offerte-uit-mail.mjs:30`, `:41`, `:104-197`) |
| `offertestatus-toets.mjs` | ja | De statuswissel uit de lijst en het detail: vragen, één POST met sleutel, afbreken, weigeren |
| `termijnen-toets.mjs` | ja | `leesSchema`, `isStandaard`, `schemaZin`, `termijnBedragen`, `schemaKort` (puur) |
| `rekenaar-toets.mjs` | ja | De rekensom Care en NERYX en `offerteBody` |
| `voorstel-toets.mjs` | ja | Conceptvoorstellen in Command en Gmail in het algemeen; volgens de kop staan andere bronnen in eigen toetsen. Of offertes erin zitten is niet nagegaan `[onbekend]` |
| `sales/toets.mjs` | ja | De Sales-schil zonder database: elke helper aanwezig, geen dubbele namen, geen opslag op het toestel, elke route van de schermen bestaat op het portaal voor de eigenaar, Idempotency-Key, menu, opmaak, de pagina laadt (`sales/toets.mjs:16-116`) |
| `kantoor/toets.mjs` (deel) | ja (`package.json:18`) | `openOffertes` (`kantoor/toets.mjs:444`) |
| `orders/toets.mjs`, `portaal/toets.mjs` (deel) | ja | De offerteroutes in de rechtenlijsten per rol op het portaal (`orders/toets.mjs:327`, `orders/toets.mjs:909`, `portaal/toets.mjs:26`) |
| `urenmcp/toets.mjs` (deel) | `[onbekend]` | De PDF-link van een eigen concept (`urenmcp/toets.mjs:481`) |

## Wat de toetsen niet dekken, voor zover te zien

- Dat de detailpagina de kaarten Offertedossier, Betaling, Controle en Versies toont: ze staan achter een `//` (`sales/schermen.js:961`) en
  `sales/toets.mjs` controleert alleen namen, routes en laden (`sales/toets.mjs:16-116`).
- Verwijderen van een offerte waaraan een webpagina, link of zending hangt (de verwijzingen zonder cascade, zie
  [knelpunten](knelpunten.md)); in de gelezen koppen geen blok daarvoor.
- De algemene voorwaarden achter de PDF: geen toets gevonden die erop controleert.
- De taak `offerte-uit-mail` met een echt model: de toets gebruikt een nagebootst model (`toets-offerte-uit-mail.mjs:3`).
- De taak `offertemail` op tijd: de toets roept de controle direct aan `[onbekend]` (niet nagegaan op regel).
- Het beheerscript `scripts/offerte-versie-samenvoegen.mjs` (OFF-40): geen toets gevonden (zoeken op de bestandsnaam en op
  `versies_samengevoegd` gaf alleen het script zelf en `sql-poort.json:209`).
- `offertekit/kit/` zelf heeft geen eigen toets in de repo; de echte kit draait één keer in `toets.mjs:1476` en in `toets-offerteimport.mjs`.
