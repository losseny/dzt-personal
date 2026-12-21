# Feature: Een PO van de klant verwerken

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [orders-en-po](../../../../v1/modules/sales/orders-en-po/orders-en-po.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

Het portaal vindt PO-mails, leest de PDF van een PO en koppelt hem aan een offerte. Het zoekt de inkoopquote en vergelijkt die. Bij een PO maakt het een factuurvoorstel, een bestelling bij de distributeur als voorstel en een todo. Dit draait als systeem; de eigenaar zegt Ja of Nee op het factuurvoorstel.

## Vervangt uit v1

- ORD-20 - De PO-ronde: PO-mails vinden en verwerken
- ORD-21 - De PDF van een PO lezen
- ORD-22 - Een PO aan een offerte koppelen (de automaat)
- ORD-23 - De inkoopquote zoeken en vergelijken
- ORD-24 - Het factuurvoorstel bij een PO
- ORD-25 - De bestelling bij de distributeur als voorstel
- ORD-26 - De todo bij een PO

## Stand in v1

Alles draait in de schaduw (beleid `po`); in de schaduw worden factuurvoorstel, bestelling en todo niet gemaakt.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 1: Twee soorten "PO" naast elkaar`
- `knelpunt 3: De PO-regel werkt voor één afzender in één vorm`
- `knelpunt 4: Koppelen op exact bedrag`
- `knelpunt 5: Wat in de schaduw is gezien, komt niet terug`
- `knelpunt 13: Hard in de code`
- `knelpunt 17: De todo hangt aan Notion`

## Hangt af van

Offertes; Facturen (het factuurvoorstel); Mail (concepten); Mail naar werk (de todo).

## Open vragen

Geen.
