# Feature: Groei: het leiderschapsrapport

> **Status:** gepland
> **Milestone:** [Milestone 17: Marketing en de onderdelen van de eigenaar](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [Privé](../../../../v1/modules/prive/prive/prive.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Alleen de eigenaar](../../../afbakening/prive.md); [drie portalen](../../../drie-portalen.md), besluit van 21 december 2026 over de schermen van de eigenaar

## Wat de gebruiker kan

Elke week en elke maand wordt een leiderschapsrapport gemaakt en per push gemeld; de eigenaar leest de rapporten terug. Alleen de eigenaar.

## Vervangt uit v1

- PRV-28 - Het leiderschapsrapport maken
- PRV-29 - Rapporten lezen

## Stand in v1

Het maken staat achter de flag `groei.rapport` (uit), het lezen achter `cc.groei` (uit).

## Wat anders moet dan in v1

- De afbakening besloot: Privé gaat mee zoals het is, in het algemene portaal; alle vijf onderdelen (Groei, Fit, Verbouwing, Financiën en Strategie) gaan mee, afgeschermd met rollen en rechten.
- knelpunt 3: Het rapport loopt los van de schakelaar van Groei.
- knelpunt 4: Een mislukt rapport blijft mislukt.
- knelpunt 5: Vaste paden en namen in de code.
- knelpunt 9: Verschillende sloten per onderdeel.

## Hangt af van

Groei: de route met coach en gewoontetracker (deze milestone); Achtergrond en AI (de taak en de push); Vandaag en dag (de agenda); Kantoor-motor (board-tips en het filter op de agenda).

## Open vragen

Geen.
