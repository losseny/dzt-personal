# FAC-06 Factuurvoorstel uit een PO: lezen, Ja en Nee

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** de PO-regel (module Orders en PO) zet bij een binnengekomen PO een factuurvoorstel klaar. De gebruiker ziet de open voorstellen; Ja maakt één conceptfactuur met de regels uit het voorstel, Nee zet het voorstel dicht. Een afgehandeld voorstel komt niet terug.
- **Stand in v1:** aan (`facturen.mjs:441-479`). `[gecontroleerd]`.
- **Wie:** lezen met `factuur.lezen` (`facturen.mjs:444`); Ja en Nee met `factuur.schrijven` (`facturen.mjs:450`, `facturen.mjs:472`). Het scherm haalt de lijst alleen op met `factuur.schrijven` (`sales/schermen.js:1479`).
- **Schermen:** kaart Factuur klaarzetten? bovenaan de tab Te factureren, met per voorstel de klant, het PO-nummer, de regels, het totaal, een waarschuwing als het PO een ander bedrag noemt, de verschillen en de knoppen Ja, zet concept klaar en Nee (`sales/schermen.js:1289-1317`, `sales/schermen.js:1537`); Nee vraagt eerst bevestiging (`sales/schermen.js:1301`). Op Geld een regel in Te doen (`sales/schermen.js:1060`).
- **Routes, functie of taak:** `GET /api/povoorstellen` (`facturen.mjs:443`), `POST /api/povoorstellen/:id/ja` (`facturen.mjs:449`), `POST /api/povoorstellen/:id/nee` (`facturen.mjs:471`).
- **Regels:**
  - De lijst toont alleen voorstellen met stand `open`, oudste eerst (`facturen.mjs:445-447`).
  - Ja: het voorstel moet bestaan en open zijn, anders 404 of 409 (`facturen.mjs:451-453`); het moet geldige regels hebben (bedrag als geheel getal tot vijftien cijfers, omschrijving tekst), anders 409 (`facturen.mjs:455-456`).
  - Ja weigert met 409 als er al een niet-geannuleerde factuur is met het PO-nummer als referentie, zonder verschil in hoofdletters of spaties (`facturen.mjs:457-458`).
  - De klant wordt gevolgd naar een samengevoegde klant (`samengevoegd_in`); bestaat die niet, dan 409 (`facturen.mjs:459-460`).
  - Het concept krijgt project, offerte, omschrijving (hooguit 2000 tekens) en referentie (het PO-nummer als er geen referentie is, hooguit 200 tekens) uit het voorstel; elke regel wordt een vrije regel (`facturen.mjs:461-465`).
  - Het voorstel krijgt stand `ja`, wie en wanneer en `concept_id` (`facturen.mjs:466`). Nee zet stand `nee` (`facturen.mjs:476`).
  - Audit `factuur.concept` en `po.voorstel.ja`, of `po.voorstel.nee` (`facturen.mjs:467-468`, `facturen.mjs:477`).
- **Gegevens:** leest en schrijft `po_order` (kolommen uit `migraties/1338-po-factuurvoorstel.sql:5-10`); schrijft `factuur`, `factuur_regel`; leest `klant`.
- **Toets:** `po/toets-voorstel.mjs:65-71` (lijst; een medewerker krijgt 403).
- **Zekerheid:** `[gecontroleerd]` voor de routes; hoe het voorstel ontstaat staat in `po/po.mjs` en is niet nagelezen `[onbekend]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| De drie routes | `facturen.mjs:443`, `facturen.mjs:449`, `facturen.mjs:471` |
| `poVoorstelKaart` | `sales/schermen.js:1293` |
| Waar het voorstel ontstaat | `po/po.mjs:298` |
