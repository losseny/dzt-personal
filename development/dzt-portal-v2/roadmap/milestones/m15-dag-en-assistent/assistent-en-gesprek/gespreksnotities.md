# Feature: Een gesprek met de assistent vastleggen

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Assistent en gesprek](../../../../v1/modules/command-kantoor-en-assistent/assistent-en-gesprek/assistent-en-gesprek.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

De assistent legt tijdens of na een gesprek een notitie vast en de eigenaar leest de gespreksnotities van vandaag terug. Alleen de eigenaar.

## Vervangt uit v1

- ASS-13 - Een gespreksnotitie vastleggen
- ASS-14 - De gespreksnotities van vandaag lezen
- ASS-38 - Een gesprek vastleggen (leg_vast)

## Stand in v1

Aan; `leg_vast` werkt via de koppeling met Claude.

## Wat anders moet dan in v1

- De afbakening besloot: Assistent en gesprek gaat mee, maar anders. In v2 komt er een koppeling voor agents met rechten per rol (eis 7) en één assistent (eis 8); de module hoort bij de kern eronder.
- knelpunt 3: Veel staat alleen in het geheugen van het proces

## Hangt af van

De koppeling voor agents (deze milestone) en Notities.

## Open vragen

Geen.
