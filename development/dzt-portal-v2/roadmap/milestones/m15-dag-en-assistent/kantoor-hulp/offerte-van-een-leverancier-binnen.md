# Feature: Een offerte van een leverancier komt binnen

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-hulp](../../../../v1/modules/command-kantoor-en-assistent/kantoor-hulp/kantoor-hulp.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Het portaal herkent een offerte van een leverancier in de mail, de secretaris meldt dat de offerte binnen is en de calculator maakt er een conceptofferte van.

## Vervangt uit v1

- KTH-13 - Een leveranciersofferte herkennen
- KTH-14 - Melding "offerte binnen" van de secretaris
- KTH-15 - Conceptofferte door de calculator

## Stand in v1

Herkennen en melden staan achter de flag `kantoor.offerte` (uit); de push gaat niet. De conceptofferte draait na Ja of vanuit het dossier.

## Wat anders moet dan in v1

- De afbakening besloot: Kantoor-hulp wordt samengevoegd. De onderdelen worden verdeeld over Sales, het ontwikkelportaal en Home.
- Dit onderdeel gaat in v2 bij Sales horen (afbakening).
- knelpunt 1: Pushes die worden aangeboden maar nooit gaan
- knelpunt 7: De calculator kent geen stille uren
- knelpunt 10: Namen en adressen in de code

## Hangt af van

Het offertedossier (deze milestone), Sales (offertes) en DZT Mail.

## Open vragen

Geen.
