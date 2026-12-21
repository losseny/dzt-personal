# Feature: Klant herkennen en de klantfeiten voor andere onderdelen

> **Status:** gepland
> **Milestone:** [m02-klanten-en-projecten](../m02-klanten-en-projecten.md)
> **Module in v1:** [klanten](../../../../v1/modules/klanten/klanten/klanten.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md); [eisen](../../../eisen.md), eis 7

## Wat de gebruiker kan

Andere onderdelen van het portaal vragen bij een klant de korte feiten, de tier, het laatste mailcontact of de klant bij een afspraak op. Mail en afspraken worden alleen aan een klant gekoppeld als dat zeker is. Agents lezen de klantfeiten via de koppeling.

## Vervangt uit v1

- KLA-11 - Mail en agenda per klant herkennen zonder gok
- KLA-12 - Tier volgt uit de Care-contracten
- KLA-29 - Klantfeiten als databasekaart
- KLA-37 - Klant en deal voor de offerte-import
- KLA-38 - Laatste mailcontact voor Opvolgen
- KLA-39 - Klant per afspraak voor Je dag en urenvoorstellen

## Stand in v1

Herkennen, de tier en de functies voor de offerte-import, Opvolgen en Je dag staan aan zonder eigen route. De klantfeiten staan achter de flag `werk` (false) en hebben geen scherm.

## Wat anders moet dan in v1

- Gaat mee zoals het is; klanten is een kernmodule die bijna elke module leest (afbakening).
- `knelpunt 6: Herkennen op naam en tekst`
- `knelpunt 7: Namen en gegevens in de code`
- `knelpunt 13: Een regel twee keer`

## Hangt af van

Care (de tier volgt uit de contracten); Mail, Offertes, Opvolgen, Uren en Vandaag en dag gebruiken deze functies; de koppeling voor agents (m06).

## Open vragen

Geen.
