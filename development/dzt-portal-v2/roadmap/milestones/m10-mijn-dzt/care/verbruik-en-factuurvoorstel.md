# Feature: Verbruik van de bundel en het factuurvoorstel

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [care](../../../../v1/modules/klanten/care/care.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

Wie facturen mag lezen ziet per contract hoeveel van de bundel verbruikt is en wat meerwerk is; wie facturen mag schrijven maakt een factuurvoorstel met termijnen en meerwerk. Care-uren tellen niet mee in het gewone urenvoorstel.

## Vervangt uit v1

- CAR-07 - Verbruik van de bundel en meerwerk berekenen
- CAR-08 - Factuurvoorstel: termijnen en meerwerk
- CAR-09 - Care-uren buiten het gewone urenvoorstel

## Stand in v1

Staat aan; het berekenen van het verbruik en de aparte Care-uren hebben geen eigen scherm.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 2: De overstapdatum staat anders in commentaar en documentatie dan in de code`
- `knelpunt 10: Het moment Termijn factureren sluit niet vanzelf`
- `knelpunt 11: Rekenregels voor periodes staan op meer plekken`
- `knelpunt 12: Een kortere laatste periode krijgt het volle bedrag`
- knelpunt 16: `GET /api/care` rekent per contract per afgelopen periode

## Hangt af van

Care-contracten; Uren; Facturen (de overstapdatum en de bedragen).

## Open vragen

Geen.
