# Feature: De klantenlijst met logo

> **Status:** gepland
> **Milestone:** [m02-klanten-en-projecten](../m02-klanten-en-projecten.md)
> **Module in v1:** [klanten](../../../../v1/modules/klanten/klanten/klanten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

Een teamlid ziet de lijst van klanten met hun logo en opent van daar een klant. Een stagiair ziet alleen klanten waar hij zelf open werk heeft.

## Vervangt uit v1

- KLA-01 - Klantenoverzicht in Command
- KLA-26 - Klantenlijst van het team
- KLA-04 - Klantlogo
- KLA-30 - Logo via de klantkaart van het team

## Stand in v1

Het overzicht in Command staat aan, maar het scherm stuurt door naar de klantenlijst van het team; die lijst en het logo daar staan achter de flag `werk` (false). Het logo in Command staat aan.

## Wat anders moet dan in v1

- Gaat mee zoals het is; klanten is een kernmodule die bijna elke module leest (afbakening).
- `knelpunt 1: Twee klantkaarten met verschillende inhoud en rechten`
- `knelpunt 5: Staat in het geheugen van het proces`
- `knelpunt 16: Het overzicht in Command zoekt per bericht`

## Hangt af van

De klantgegevens zelf (feature klantgegevens bijhouden en de overstap van de klantgegevens); rechten en rollen uit het fundament.

## Open vragen

Geen.
