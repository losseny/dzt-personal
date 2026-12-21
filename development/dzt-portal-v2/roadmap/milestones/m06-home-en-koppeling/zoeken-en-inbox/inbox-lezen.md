# Feature: De eigen inbox lezen en bijhouden

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Zoeken en inbox](../../../../v1/modules/schil-en-home/zoeken-en-inbox/zoeken-en-inbox.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md)

## Wat de gebruiker kan

Een medewerker ziet in elke app een belletje met een teller en opent het venster Inbox met zijn meldingen. Hij zet een melding of alles op gelezen, veegt een melding weg en zet hem terug, haalt alles weg met Ongedaan en opent een melding in zijn module. Oude regels worden na 30 dagen opgeruimd.

## Vervangt uit v1

- ZOE-10 - De eigen inbox lezen
- ZOE-11 - Een melding of alles op gelezen zetten
- ZOE-12 - Een melding wegvegen en terugzetten
- ZOE-13 - Alles weg en Ongedaan
- ZOE-14 - Oude regels opruimen na 30 dagen
- ZOE-21 - Het belletje met teller in elke app
- ZOE-22 - Het venster Inbox: de lijst van meldingen
- ZOE-23 - Een melding openen in zijn module

## Stand in v1

Alles staat aan volgens de ontleding.

## Wat anders moet dan in v1

- De afbakening besloot: Zoeken en inbox gaat mee zoals het is.
- De afbakening noemt de inbox vroeg nodig, omdat veel modules hem vullen.
- knelpunt 14: Opruimen hangt aan een handeling van de gebruiker
- knelpunt 15: Een ongelezen regel verloopt nooit
- knelpunt 21: De hosts van de modules staan hard in het script van het belletje
- knelpunt 25: Op gelezen zetten faalt stil

## Hangt af van

Identiteit (Milestone 1).

## Open vragen

Geen.
