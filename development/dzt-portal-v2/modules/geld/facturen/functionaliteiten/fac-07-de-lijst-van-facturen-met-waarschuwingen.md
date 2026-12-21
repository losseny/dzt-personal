# FAC-07 De lijst van facturen met waarschuwingen

**Module:** [Facturen](../facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** alle facturen van het portaal (concept, uitgegeven en geannuleerd) met klant, project, bedragen en per factuur de stand van de mail, de reden van annuleren, de stand bij Exact en vier waarschuwingen: lijkt al gefactureerd, lijkt gelijk aan een ander concept, invulveld in de tekst en twijfel over de btw. De waarschuwingen veranderen niets.
- **Stand in v1:** aan (`facturen.mjs:260-274`). `[gecontroleerd]`.
- **Wie:** `factuur.lezen` (`facturen.mjs:261`).
- **Schermen:** het overzicht Facturen (FAC-09); de tegel Verkoop op Geld (`sales/schermen.js:1049`, `sales/schermen.js:1066`); de ochtendbriefing (`vandaag/open.mjs:545`); de sectie van de eigenaar (`sectie/sectie.mjs:134`); via Claude de tool `facturen_lezen` (`urenmcp/mcp.mjs:649`).
- **Routes, functie of taak:** `GET /api/facturen` (`facturen.mjs:260`); de SQL-delen `DUBBEL_VAN` (`facturen.mjs:31-41`), `DUBBEL_CONCEPT` (`facturen.mjs:55-60`), `INVULVELD` (`facturen.mjs:45-46`), `BTW_TWIJFEL` (`facturen.mjs:48-51`); de totalen met `totalen` (`facturen.mjs:106-109`).
- **Regels:**
  - Volgorde: concepten eerst, dan op datum aflopend, zonder datum eerst (`facturen.mjs:272`).
  - Netto is de som van de regels; btw één keer op het netto; totaal is netto plus btw (`facturen.mjs:266`, `facturen.mjs:273`, `facturen.mjs:106-109`).
  - `mail_status`: `verstuurd` als een mailconcept van deze factuur verstuurd is, anders `klaar` als er een klaarstaat, anders leeg (`facturen.mjs:262-267`).
  - `dubbel_van` (alleen bij een concept van soort factuur): het nummer van een uitgegeven portaalfactuur of een open of betaalde Harvest-factuur van dezelfde klant, gedateerd vanaf 30 dagen voor het maken van het concept, met dezelfde referentie, dezelfde offerte of hetzelfde nettobedrag. Bij Harvest telt ook een bedrag inclusief btw binnen 2 cent en het PO-nummer van de offerte als referentie; een Harvest-nummer dat ook als uitgegeven portaalfactuur bestaat telt niet (`facturen.mjs:27-41`).
  - `dubbel_concept`: het oudste ander concept van dezelfde klant met dezelfde omschrijving en precies dezelfde regels (tekst en bedrag), als geen van beide een termijn is (`facturen.mjs:52-60`).
  - `invulveld`: tekst tussen rechte haken van 2 tot 200 tekens in de omschrijving of een regel, behalve `[OF-…]` (`facturen.mjs:44-46`).
  - `btw_twijfel`: een concept met btw terwijl de laatste uitgegeven factuur aan die klant (portaal of Harvest) zonder btw was (`facturen.mjs:47-51`).
  - `exact_stand` uit `factuur_exact` (`facturen.mjs:270`).
  - Geen limiet op het aantal rijen in de route.
- **Gegevens:** leest `factuur`, `factuur_regel`, `factuur_mail`, `factuur_exact`, `harvest_factuur`, `offerte`, `klant`, `project`.
- **Toets:** `toets.mjs:680-728` (lijkt dubbel en de waarschuwingen); `sectie/toets.mjs:22` en `sectie/toets.mjs:84`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `'GET /api/facturen'` | `facturen.mjs:260` |
| `DUBBEL_VAN`, `DUBBEL_CONCEPT`, `INVULVELD`, `BTW_TWIJFEL` | `facturen.mjs:33`, `facturen.mjs:56`, `facturen.mjs:46`, `facturen.mjs:48` |
