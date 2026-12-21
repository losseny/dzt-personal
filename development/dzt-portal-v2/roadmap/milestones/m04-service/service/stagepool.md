# Feature: De stagepool

> **Status:** gepland
> **Milestone:** [Milestone 4: Service](../m04-service.md)
> **Module in v1:** [Service](../../../../v1/modules/werk/service/service.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het team zet een ticket in de stagepool; een stagiair pakt het op en het team doet de review. Na 30 dagen in de pool komt er een melding.

## Vervangt uit v1

- SVC-49 - Naar de stagepool
- SVC-50 - Oppakken en review
- SVC-51 - Melding na 30 dagen in de pool

## Stand in v1

Achter `werk`, `werk.schrijver` en `werk.stagepool` (beginwaarde aan).

## Wat anders moet dan in v1

- De afbakening besloot: Service gaat mee, maar anders, in het algemene portaal. Het is een kernmodule.
- knelpunt 8: Schrijven buiten `wijzig()`
- knelpunt 10: De foutmelding van een stagiair

## Hangt af van

Tickets maken en afhandelen (deze module).

## Open vragen

Geen.
