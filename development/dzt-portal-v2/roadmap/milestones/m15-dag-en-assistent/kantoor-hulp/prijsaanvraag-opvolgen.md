# Feature: Een prijsaanvraag bij een leverancier opvolgen

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-hulp](../../../../v1/modules/command-kantoor-en-assistent/kantoor-hulp/kantoor-hulp.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Het portaal herkent dat een prijsaanvraag is verstuurd en of een leverancier antwoordt met een prijs of een ander antwoord. Blijft een antwoord uit, dan komt er een voorstel om op te volgen, later een voorstel om te bellen; na een voorbije streefdatum een melding. Een verstuurde prijsaanvraag is met de hand te koppelen.

## Vervangt uit v1

- KTH-03 - Een verstuurde prijsaanvraag met de hand koppelen
- KTH-04 - Verzending van een prijsaanvraag herkennen
- KTH-05 - Antwoord van een leverancier herkennen: prijs of antwoord
- KTH-06 - Opvolgvoorstel na twee werkdagen zonder antwoord
- KTH-07 - Opvolgconcept na Ja in het Kantoor
- KTH-08 - Bellen na vier werkdagen zonder antwoord
- KTH-09 - Melding bij een voorbije streefdatum

## Stand in v1

De herkenning en de meldingen lopen met de motor (`kantoor.motor`); de pushes gaan niet. Het opvolgvoorstel staat in de schaduw (beleid `opvolgconcept`); de bron van het opvolgconcept na Ja is onbekend.

## Wat anders moet dan in v1

- De afbakening besloot: Kantoor-hulp wordt samengevoegd. De onderdelen worden verdeeld over Sales, het ontwikkelportaal en Home.
- Dit onderdeel gaat in v2 bij Sales horen (afbakening).
- knelpunt 1: Pushes die worden aangeboden maar nooit gaan
- knelpunt 2: Een stand die gelezen wordt maar nergens geschreven
- knelpunt 3: Een afhandeling zonder bekende bron
- knelpunt 4: De koppeling hangt aan tekst
- knelpunt 5: Prijs of antwoord op één patroon
- knelpunt 6: Werkdagen zonder feestdagen

## Hangt af van

Het offertedossier (deze milestone), de motor van het Kantoor en DZT Mail (verzonden mail en concepten).

## Open vragen

Geen.
