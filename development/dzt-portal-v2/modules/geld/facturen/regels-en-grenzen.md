# Facturen: regels en harde grenzen

**Module:** [Facturen](facturen.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat de module altijd afdwingt

- **Geld alleen voor de eigenaar.** Bij het inloggen vallen alle rechten die met `factuur.` (en `geld.`, `bank.`, `tarief.`) beginnen weg voor ieder account behalve dat van de eigenaar (`server.mjs:320-322`, `server.mjs:524`). De rollen admin en finance hebben de rechten in `rol_permissie` (`migraties/011-facturen.sql:99-103`, `migraties/015-factuur-mail-betaling.sql:48`), maar houden ze niet. `[gecontroleerd]`
- **Op het portaal alleen de eigenaar.** De factuurroutes staan in `PORTAAL_EIGENAAR_ROUTES` (`server.mjs:297-299`); na de identiteit geeft het portaal 404 aan ieder ander dan de eigenaar voor wat niet in `portaalMag` staat (`server.mjs:1550`). Daarbij geldt het tweede slot van de eigenaar op het portaal en op `sales.` (`server.mjs:319`, `server.mjs:1530-1538`). Op `sales.dztechnologies.dev` bestaan de factuurroutes niet (`server.mjs:256`, `server.mjs:1342`). `[gecontroleerd]`
- **Nooit twee keer factureren.** Een uur, rit, bon of Care-periode staat op hooguit één niet-vrijgegeven factuurregel (unieke indexen `migraties/011-facturen.sql:67`, `migraties/017-ritten-export-factuur-amex.sql:36`, `migraties/025-bonnen-doorbelasten.sql:8`, `migraties/023-care-contracten.sql:23`); een offerte per termijn hooguit één niet-geannuleerde factuur (`migraties/1013-termijnen-en-verwijderen.sql:20-21`); per factuur hooguit één niet-geannuleerde creditnota (`facturen.mjs:565`); per PO-nummer geen tweede factuur uit een voorstel (`facturen.mjs:457-458`). `[gecontroleerd]`
- **Uitgegeven is onveranderlijk.** De trigger `factuur_slot` weigert elke wijziging aan een uitgegeven of geannuleerde factuur behalve overdracht, betaling, `betaald_gezet` en `row_version`; wissen kan nooit (`migraties/1375-harvest-betaald-portaal.sql:20-32`). De trigger `factuur_regel_slot` laat regels van een niet-concept alleen van niet-vrij naar vrij gaan (`migraties/011-facturen.sql:88-97`). `[gecontroleerd]`
- **Geen gat in de reeks.** Het nummer wordt in dezelfde transactie getrokken als de PDF; faalt de PDF, dan valt alles terug (`facturen.mjs:497`, `facturen.mjs:523-538`). De teller komt nooit onder het hoogste Harvest-nummer (`facturen.mjs:520-524`). Een tweede uitgifte wacht hooguit 5 seconden (`facturen.mjs:500-501`). `[gecontroleerd]`
- **Wijzigen alleen op de laatste versie.** Een concept bewerken vraagt de huidige `row_version` (`facturen.mjs:405-406`). `[gecontroleerd]`
- **Het portaal verstuurt de factuur niet uit zichzelf.** Routes van deze module maken alleen een concept in Gmail (`facturen.mjs:610`, `facturen.mjs:631-632`) en kijken of het verstuurd is (`facturen.mjs:143-146`). Versturen vanaf het scherm gaat via de route van de conceptenstapel op een klik met bevestiging (FAC-24, `sales/schermen.js:2097-2140`). `[gecontroleerd]`
- **Bedragen in hele centen.** Zie FAC-29 en [gegevens](gegevens.md). `[gecontroleerd]`
- **Tekst op de PDF wordt ge-escaped** (`factuur_pdf.mjs:24-25`). `[gecontroleerd]`
- **CSV tegen formules.** Een cel die met `=`, `+`, `-`, `@`, tab of CR begint, krijgt een apostrof, behalve een bedrag (`facturen.mjs:138-139`). `[gecontroleerd]`
- **De grens van de overstap.** Uren van vóór `UREN_VANAF` (`2026-11-28`) komen nooit op een factuur, net als uren die uit Harvest komen (`facturen.mjs:84-87`, `facturen.mjs:171-174`); uitgeven kan vanaf dezelfde datum (`facturen.mjs:510`). `[gecontroleerd]`

## Audit

Elke schrijvende stap schrijft een regel in `audit_event` via `audit` uit `hulp.mjs` (`facturen.mjs:12`). De acties:

| Actie | Waar |
|---|---|
| `factuur.concept` | `facturen.mjs:375`, `facturen.mjs:467` |
| `factuur.gewijzigd` | `facturen.mjs:437` |
| `klant.factuurgegevens` | `facturen.mjs:395` |
| `factuur.geannuleerd` (alleen de code) | `facturen.mjs:493` |
| `factuur.uitgegeven` (nummer, totaal, sha256) | `facturen.mjs:547` |
| `factuur.proforma` (ook bij een GET) | `facturen.mjs:220` |
| `factuur.credit_concept` (aantal tekens van de reden) | `facturen.mjs:574` |
| `factuur.overdracht` | `facturen.mjs:585` |
| `factuur.betaling` | `facturen.mjs:606` |
| `harvestfactuur.betaling` | `facturen.mjs:78` |
| `factuur.mailconcept` | `facturen.mjs:628` |
| `factuur.proformaconcept` | `facturen.mjs:640` |
| `factuur.verstuurd_gezien` | `facturen.mjs:157` |
| `po.voorstel.ja`, `po.voorstel.nee` | `facturen.mjs:468`, `facturen.mjs:477` |
| `instelling.bedrijf` (namen van de ingevulde velden) | `facturen.mjs:686` |

## Privacy en wat nooit wordt bewaard

- De tekst van een mail wordt niet bewaard, alleen aan, onderwerp, bestandsnaam en hash (`migraties/015-factuur-mail-betaling.sql:28`, `facturen.mjs:626-627`). `[gecontroleerd]`
- De vrije toelichting bij annuleren en de reden van een creditnota gaan niet in de audit (`facturen.mjs:493`, `facturen.mjs:574`). `[gecontroleerd]`
- Een voorbeeld-PDF en een pro forma worden niet bewaard (`facturen.mjs:207`). `[gecontroleerd]`
- De taak `factuurmail` logt alleen ids en standen (`server.mjs:2360`). `[gecontroleerd]`

## Idempotentie

De schermen sturen bij de meeste schrijvende verzoeken een sleutel mee (`nieuweSleutel()`, bijvoorbeeld `sales/schermen.js:1504`, `sales/schermen.js:1960`); de afhandeling daarvan staat in de server en is hier niet nagelezen `[onbekend]`. Opslaan van de kop van een concept (`PUT /api/facturen/:id`) gaat zonder sleutel en leunt op `row_version` (`sales/schermen.js:1922`).
