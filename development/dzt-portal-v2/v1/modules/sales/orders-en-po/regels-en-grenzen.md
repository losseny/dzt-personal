# Orders en PO: regels en grenzen

**Module:** [Orders en PO](orders-en-po.md) · **Meetpunt:** `dzt-portal`, branch `module-1-uren`, commit `32aa05d1` (20 december 2026).

## Wat de module nooit doet

- Geen model: alle drie de onderdelen zijn regels (`orders/orders.mjs:2`, `orders/inkoopstatus.mjs:3`, `orders/inkooptaken.mjs:2`, `po/po.mjs:3-4`, `inkooporder/inkooporder.mjs:3`).
- Het orderoverzicht verandert geen status van een offerte, verstuurt niets en raakt agenda, Notion en Harvest niet (`orders/orders.mjs:9-11`, `orders/orders.mjs:350`).
- De PO-regel verstuurt niets: de bestelling is een voorstel in Command en gaat pas op een klik naar Gmail; versturen blijft een knop van de eigenaar (`po/po.mjs:13-14`, `po/po.mjs:329`). De factuur komt pas na een Ja (`po/po.mjs:9-11`).
- De bestelmail noemt nooit de PO, de verkoopprijs of de eindklant (`po/po.mjs:175`).
- Een inkooporder bevat geen bedrag en geen klantnaam (behalve in een bewust gekozen afleveradres) en wordt niet verstuurd (`inkooporder/inkooporder.mjs:8-9`, `inkooporder/inkooporder.mjs:15`, `inkooporder/inkooporder.mjs:160`, `inkooporder/inkooporder.mjs:165-166`).
- Een inkooporder wordt nooit verwijderd of gewijzigd, alleen ingetrokken; ook de databaserechten staan dat niet toe (`inkooporder/inkooporder.mjs:14`, `migraties/1410-inkooporder.sql:29-34`).
- Inkooptaken bevatten nooit bedragen of marges (`orders/inkooptaken.mjs:14`, `orders/inkooptaken.mjs:61-65`).
- De automatische inkoopstatus gaat alleen omhoog en nooit naar klaar (`orders/inkoopstatus.mjs:13`, `orders/inkoopstatus.mjs:100-101`).
- Het PDF-script schrijft geen bestanden en niets op stderr (`po/pdftekst.py:7-8`).

## De inkoop in `klanten/inkoop.mjs`

Verhuisd uit [regels en grenzen van Klanten](../../klanten/klanten/regels-en-grenzen.md) op 21 december 2026; het bestand hoort sinds het besluit van Losseny van die dag bij deze module. De beschrijving staat in [ORD-04](functionaliteiten/overzicht/ord-04-signalen-let-op.md).

- **Linear alleen lezen.** Er gaat alleen een GraphQL-query naar Linear, geen mutation (`klanten/inkoop.mjs:2`, `klanten/inkoop.mjs:7`, `klanten/inkoop.mjs:59-63`).
- **Een project via een id, nooit op naam.** Een inkoopregel hoort bij een project via de project-id aan het eind van de URL van het Linear-project of via `project_id` (`klanten/inkoop.mjs:3-4`, `klanten/inkoop.mjs:105-108`).
- **Niet gelezen is niet leeg.** `leesInkoop` geeft `null` zonder sleutel, als Linear faalde of als de lezing ouder is dan 30 minuten; meer dan vijf pagina's telt als niet gelezen, nooit stil afgekapt (`klanten/inkoop.mjs:79`, `klanten/inkoop.mjs:86-87`, `klanten/inkoop.mjs:89-93`). Het klantprofiel toont dan "geen verbinding met Linear" (KLA-07).

## Sloten

| Slot | Vindplaats |
|---|---|
| Orders: alleen de eigenaar (`cc.eigenaar` en e-mail gelijk aan `EIGENAAR`), anders 404 | `orders/orders.mjs:264`, `server.mjs:316` (adres niet overgenomen) |
| Orders op het portaal: alleen in de lijsten van de eigenaar | `server.mjs:280`, `server.mjs:291`, `server.mjs:309` |
| Het agent-account: niet in `AGENT_ROUTES` voor orders | `server.mjs:380-388` |
| Inkooporders: `werk.gebruiken`, geen stagiair, partner, klant of agent, flag `werk` | `inkooporder/inkooporder.mjs:119` |
| Inkooporders op het portaal en op de host van Werk: `WERK_PAD` en `WERK_SCHIL` | `server.mjs:250-251`, `server.mjs:276-277` |
| Optimistisch slot op de offerte (`row_version`) bij PO en project | `orders/orders.mjs:266-273` |
| `FOR UPDATE` op offerte, project, taak, wissel en inkooporder | `orders/orders.mjs:268`, `orders/orders.mjs:405`, `orders/orders.mjs:408`, `orders/inkooptaken.mjs:72`, `orders/inkooptaken.mjs:76`, `orders/inkoopstatus.mjs:76-77`, `inkooporder/inkooporder.mjs:149`, `inkooporder/inkooporder.mjs:204`, `inkooporder/inkooporder.mjs:208` |
| Advisory lock voor de automatische inkoopstatus (daglimiet) | `orders/inkoopstatus.mjs:63` |
| Advisory lock voor het nummer van een inkooporder | `inkooporder/inkooporder.mjs:170` |
| Geen schrijven in een afgerond project | `orders/orders.mjs:409`, `orders/inkooptaken.mjs:77`, `orders/inkoopstatus.mjs:71`, `orders/inkoopstatus.mjs:107`, `inkooporder/inkooporder.mjs:151` |

## Idempotentie

| Wat | Hoe | Vindplaats |
|---|---|---|
| Eén `po_order` per bericht | `bericht_id` uniek, `ON CONFLICT DO NOTHING` | `migraties/1136-po.sql:7`, `po/po.mjs:253` |
| Eén factuurvoorstel per PO-nummer | zoeken naar factuur, archief en eerder voorstel | `po/po.mjs:302-310` |
| Eén bestelvoorstel per PO | sleutel `po-bestelvoorstel-<id>` | `po/po.mjs:334-338` |
| Eén todo per PO | markering `po:<id>` | `po/po.mjs:348` |
| Eén automatische wissel per concept of gesprek en stap | `order_inkoop_actie.sleutel` uniek | `migraties/1157-orders-inkoopstatus.sql:6`, `orders/inkoopstatus.mjs:64-65` |
| Eén set inkooptaken per offerte | een auditregel `order.inkooptaken` | `orders/inkooptaken.mjs:17-18`, `orders/inkooptaken.mjs:79` |
| Knoppen in Orders met een Idempotency-Key | Maak inkooptaken, Ongedaan, + Taak | `orders/scherm.js:62`, `orders/scherm.js:94`, `orders/scherm.js:124` |

## Audit

De module schrijft deze acties, met alleen ids en codes:

| Actie | Vindplaats |
|---|---|
| `order.po`, `order.po_gewist` | `orders/orders.mjs:369` |
| `order.project` | `orders/orders.mjs:383` |
| `order.inkoop_ongedaan` | `orders/orders.mjs:415` |
| `order.inkooptaken` | `orders/inkooptaken.mjs:111` |
| `order.inkoop_vanzelf` (zonder actor) | `orders/inkoopstatus.mjs:103` |
| `inkooporder.gemaakt`, `inkooporder.ingetrokken` | `inkooporder/inkooporder.mjs:198`, `inkooporder/inkooporder.mjs:215` |

De PO-regel schrijft geen audit; zijn spoor is `po_order` en het log met codes (`po/po.mjs:18`, `server.mjs:1960`).

## Privacy

- In logboek en audit alleen ids en codes (`orders/orders.mjs:11`, `orders/inkoopstatus.mjs:16`, `po/po.mjs:18`, `inkooporder/inkooporder.mjs:16`).
- Een referentie op een inkooporder gebruikt de projectcode alleen als die kort en zonder spaties is, anders `P-<id>`, omdat een code een klantnaam kan dragen (`inkooporder/inkooporder.mjs:48-49`).
- De PDF van de PO van de klant wordt niet bewaard: `po_order` heeft er geen kolom voor (`migraties/1136-po.sql:5-25`). De quote bij het bestelvoorstel is een verwijzing (`migraties/1136-po.sql:33-34`).
