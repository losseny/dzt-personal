# Feature: Home op het toestel: beginscherm, pushmeldingen en offline

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Home](../../../../v1/modules/schil-en-home/home/home.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md)

## Wat de gebruiker kan

Een medewerker zet het portaal op het beginscherm van zijn toestel en zet meldingen op dat toestel aan. De servicewerker van Home toont pushmeldingen en bewaart de schil. Met offline zet Home zich op het toestel en zet het de werkers van andere modules klaar.

## Vervangt uit v1

- HOM-22 - Meldingen op dit toestel aanzetten
- HOM-33 - Offline: Home op het toestel en de werkers klaarzetten
- HOM-34 - De servicewerker van Home: pushmeldingen tonen en de schil bewaren
- HOM-35 - Het portaal op het beginscherm

## Stand in v1

Het beginscherm en het aanzetten van meldingen staan aan. Offline staat achter de flag `portaal.offline` (beginwaarde false); de servicewerker staat aan als hij is geregistreerd.

## Wat anders moet dan in v1

- De afbakening besloot: Home gaat mee, maar anders. Home is het beginscherm van het algemene portaal.
- knelpunt 16: De werker van Home neemt pushmeldingen van andere modules over
- knelpunt 17: Opruimen van offline hangt aan het openen van Home

## Hangt af van

De offline-hulp en de servicewerker van de schil (Milestone 1); de servicewerkers van Uren (Milestone 3), Service (Milestone 4) en Learning (Milestone 16).

## Open vragen

Geen.
