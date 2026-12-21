# ORD-24 Het factuurvoorstel bij een PO

**Module:** [Orders en PO](../../orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

- **Wat:** bij een gekoppelde PO legt de regel een factuurvoorstel klaar: de regels van de offerte, het PO-nummer als referentie en in de omschrijving de PO-omschrijving, het afleveradres, de btw-regel, de aanvrager en het offertenummer. Het concept komt pas na het Ja van de eigenaar in Geld › Verkoop (module Facturen).
- **Stand in v1:** alleen als beleid `po` op `aan` staat (beginwaarde `schaduw`) (`po/po.mjs:295`, `migraties/1136-po.sql:31`). `[gecontroleerd]`.
- **Wie:** geen gebruiker bij het maken; Ja en Nee zijn routes van Facturen (`facturen.mjs:443-476`).
- **Schermen:** geen scherm in deze module; "Factuur klaarzetten?" in Verkoop staat in de module Facturen.
- **Routes, functie of taak:** `eenPo` stap 3 (`po/po.mjs:297-327`); `portaalFactuur` (`po/po.mjs:167-172`) bouwt op `factuurVoorstel` (`po/po.mjs:150-161`).
- **Regels:**
  - Alleen met een klant in het portaal (`po/po.mjs:301`).
  - Geen nieuw voorstel als dit bericht al een voorstel heeft (een nieuwe poging), als er een factuur is met dit PO-nummer als referentie (ook een geannuleerde), een niet-geannuleerde factuur bij deze offerte, een Harvest-factuur in het archief met dit nummer, of een eerder voorstel voor hetzelfde nummer bij een andere PO-mail (`po/po.mjs:297-310`).
  - De aanvrager bij een Harvest-estimate: de naam van de ontvanger van de verzonden mail met de PDF van die estimate, zonder labels tussen haken (`po/po.mjs:312-318`).
  - Wijkt de som van de regels af van het PO-bedrag, dan een verschil `factuur_wijkt_af` (`po/po.mjs:319-321`).
  - Het voorstel (klant, project en offerte bij een portaalofferte, omschrijving tot 2000 tekens, referentie, regels, aanvrager, factuuradres) komt in `po_order.voorstel` met stand `open` (`po/po.mjs:322-325`, `po/po.mjs:169-171`).
  - `factuurVoorstel` geeft de vorm van een Harvest-factuur (betaaltermijn uit de PO als Harvest hem kent, anders de vorige of `net 30`); de code gebruikt hem alleen nog als bron voor `portaalFactuur` (`po/po.mjs:150-161`, `po/po.mjs:168`).
- **Gegevens:** leest `po_order`, `factuur`, `harvest_factuur`, `klant`, `mail_messages`; Gmail (zoeken in verzonden); schrijft `po_order`.
- **Toets:** `po/toets.mjs:76-89`, `po/toets.mjs:103-129`; `po/toets-voorstel.mjs:1-131`.
- **Zekerheid:** `[gecontroleerd]`.

## Ingangen voor het vervolgonderzoek

| Functie of onderdeel | Bestand en regel |
|---|---|
| `portaalFactuur`, `factuurVoorstel`, de query `al` | `po/po.mjs:167`, `po/po.mjs:150`, `po/po.mjs:303` |
| Ja en Nee (module Facturen) | `facturen.mjs:449`, `facturen.mjs:471` |
