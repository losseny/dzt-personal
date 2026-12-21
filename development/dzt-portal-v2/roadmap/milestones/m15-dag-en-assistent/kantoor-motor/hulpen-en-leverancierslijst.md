# Feature: Ticket- en mailhulpen en de lijst van leveranciers

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-motor](../../../../v1/modules/command-kantoor-en-assistent/kantoor-motor/kantoor-motor.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Andere modules gebruiken de ticket- en mailhulpen van het Kantoor. De lijst van leveranciers wordt beheerd onder Producten en gebruikt door Kantoor-hulp en DZT Mail.

## Vervangt uit v1

- KTM-47 - Ticket- en mailhulpen voor andere modules
- KTM-48 - De lijst van leveranciers

## Stand in v1

Aan.

## Wat anders moet dan in v1

- De afbakening besloot: het Kantoor gaat mee, maar anders. De admin-agent volgt het Kantoor met Chief op (eis 9).
- knelpunt 4: Namen, adressen en domeinen hard in de code
- knelpunt 5: Linear-namen voor Service-tickets
- knelpunt 14: De lijst van leveranciers staat in `kantoor/`

## Hangt af van

Werk (Service en Linear), DZT Mail en Producten.

## Open vragen

Geen.
