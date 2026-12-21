# Feature: Offertes, orders en facturen in Mijn DZT

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [klantportaal](../../../../v1/modules/klanten/klantportaal/klantportaal.md)
> **Portaal:** Mijn DZT
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md); [drie portalen](../../../drie-portalen.md); [eisen](../../../eisen.md), eis 4

## Wat de gebruiker kan

Een klant ziet zijn offertes met de PDF, vraagt een akkoord op een offerte zonder webpagina, volgt orders en leveringen en ziet facturen en creditnota's. De eigenaar houdt de zendingen bij.

## Vervangt uit v1

- KPO-11 - Quotes: de offertes en de PDF van een versie
- KPO-12 - Akkoord vragen op een offerte zonder webpagina
- KPO-13 - Orders en leveringen: de trein
- KPO-14 - Zendingen bijhouden door de eigenaar
- KPO-15 - Invoices: facturen en creditnota's met de PDF

## Stand in v1

Achter de flag `klantportaal` (false). Zendingen bijhouden staat aan, zonder flag in de route.

## Wat anders moet dan in v1

- Gaat mee, maar anders: dit is het portaal Mijn DZT, een eigen voorkant op dezelfde kern, van buiten bereikbaar, ook met on-prem (afbakening; besluit over de drie portalen).
- `knelpunt 3: Zendingen zonder controle op order of volgorde`
- `knelpunt 10: Twee wegen voor een akkoord van de klant`

## Hangt af van

Mijn DZT openen; Offertes, Orders en PO en Facturen.

## Open vragen

Geen.
