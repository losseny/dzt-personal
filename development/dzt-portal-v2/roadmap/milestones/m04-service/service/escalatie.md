# Feature: Escalatie van tickets die niet opgepakt worden

> **Status:** gepland
> **Milestone:** [Milestone 4: Service](../m04-service.md)
> **Module in v1:** [Service](../../../../v1/modules/werk/service/service.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het team ziet het rooster en de tickets die nog niet zijn opgepakt. Een ronde escaleert in trappen, bij trap 3 met een mail. Elke ochtend komt er een bundel van Triage.

## Vervangt uit v1

- SVC-41 - Het rooster en Nog niet opgepakt
- SVC-42 - De escalatieronde
- SVC-43 - Mail bij trap 3
- SVC-44 - De ochtendbundel van Triage

## Stand in v1

Het rooster achter `werk`. De escalatieronde (`support.escalatie`) en de mail bij trap 3 zijn aangezet; de ochtendbundel staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: Service gaat mee, maar anders, in het algemene portaal. Het is een kernmodule.
- knelpunt 1: Namen en adressen hard in de code
- knelpunt 2: Het Care-niveau uit tekst
- knelpunt 7: Vaste grenzen met een "ponytail"
- knelpunt 11: Het team van trap 2 volgt het rooster

## Hangt af van

Tickets vinden en lezen (deze module), Care (milestone 10) voor het Care-niveau en de meldingen (milestone 6).

## Open vragen

Geen.
