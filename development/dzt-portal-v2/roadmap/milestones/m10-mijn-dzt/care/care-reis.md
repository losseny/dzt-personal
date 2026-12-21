# Feature: De Care-reis

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [care](../../../../v1/modules/klanten/care/care.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

Per contract loopt een kalender van momenten. De reis zet mailvoorstellen, tickets en rijen op Open klaar; wie facturen mag schrijven vinkt een moment af en de reis staat op de klantkaart. Bij de start gaan de onboardingmails.

## Vervangt uit v1

- CAR-10 - De kalender van de Care-reis
- CAR-11 - De ronde van de Care-reis
- CAR-12 - Mailvoorstellen van de reis in Command
- CAR-13 - Tickets van de reis in Service
- CAR-14 - Momenten op Open
- CAR-15 - De Care-reis op de klantkaart
- CAR-16 - Een moment afvinken
- CAR-17 - De onboardingmails van Neryx

## Stand in v1

De kalender, de reis op de klantkaart en afvinken staan aan. De ronde draait in de schaduw; mailvoorstellen, tickets, de rijen op Open en de onboardingmails staan achter de flag `care.reis` (false).

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 1: Twee welkomstmails voor hetzelfde contract`
- `knelpunt 6: Namen en gegevens hard in de code`
- `knelpunt 8: Het Health Check-moment past niet bij een rapport per maand`
- `knelpunt 10: Het moment Termijn factureren sluit niet vanzelf`
- `knelpunt 11: Rekenregels voor periodes staan op meer plekken`
- `knelpunt 14: De Care-reis bestaat niet op het portaal`

## Hangt af van

Care-contracten; Mail (concepten in DZT Mail); Service (tickets); Vandaag en dag (Open); de klantkaart.

## Open vragen

Geen.
