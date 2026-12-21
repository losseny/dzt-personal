# Feature: De regels en beslisbomen van Vraag DZT beheren

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Assistent en gesprek](../../../../v1/modules/command-kantoor-en-assistent/assistent-en-gesprek/assistent-en-gesprek.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Een beheerder leest de regels van Vraag DZT met hun meting, zet een regel aan of terug in de schaduw en keurt een beslisboom.

## Vervangt uit v1

- ASS-44 - Regels en meting lezen
- ASS-45 - Een regel aanzetten of terug in de schaduw
- ASS-46 - Een beslisboom keuren

## Stand in v1

Aan, zonder scherm: de regels en de meting zijn alleen via de API of het commando te zien. De zaairegels staan in de schaduw.

## Wat anders moet dan in v1

- De afbakening besloot: Assistent en gesprek gaat mee, maar anders. In v2 komt er een koppeling voor agents met rechten per rol (eis 7) en één assistent (eis 8); de module hoort bij de kern eronder.
- knelpunt 9: Een route zonder scherm

## Hangt af van

Vraag DZT (deze milestone) en Learning.

## Open vragen

Geen.
