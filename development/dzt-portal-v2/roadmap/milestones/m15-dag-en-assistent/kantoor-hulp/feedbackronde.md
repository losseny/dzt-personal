# Feature: De feedbackronde: meldingen laten oplossen

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-hulp](../../../../v1/modules/command-kantoor-en-assistent/kantoor-hulp/kantoor-hulp.md)
> **Portaal:** ontwikkeling
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Een ronde leest de open meldingen en wat uitgevoerd moet worden, legt een oordeel vast en lost een melding binnen de coderollen zelf op en rolt de oplossing uit. Voor meldingen buiten de coderollen geeft de ronde alleen een oordeel. De beheerder ziet de ronde in Achtergrond.

## Vervangt uit v1

- KTH-30 - De feedbackronde leest open meldingen en wat uitgevoerd moet worden
- KTH-31 - Een oordeel van de feedbackronde vastleggen
- KTH-32 - Alleen een oordeel voor meldingen buiten de coderollen
- KTH-33 - Zelf oplossen en uitrollen: maak en uitrol
- KTH-34 - De feedbackronde zichtbaar in Achtergrond

## Stand in v1

Aan als script; de geplande taak staat buiten de repo. Maak en uitrol alleen op Windows.

## Wat anders moet dan in v1

- De afbakening besloot: Kantoor-hulp wordt samengevoegd. De onderdelen worden verdeeld over Sales, het ontwikkelportaal en Home.
- Dit onderdeel gaat in v2 bij het ontwikkelportaal horen (afbakening; milestone 18).
- knelpunt 16: De uitrol uit feedback raakt productie direct
- knelpunt 17: Een grens die alleen in commentaar staat

## Hangt af van

Achtergrond (achtergrond-en-ai), de release notes (samenwerking, milestone 18) en de uitrol.

## Open vragen

Geen.
