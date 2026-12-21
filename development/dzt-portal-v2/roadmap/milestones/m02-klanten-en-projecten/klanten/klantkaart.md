# Feature: De klantkaart

> **Status:** gepland
> **Milestone:** [m02-klanten-en-projecten](../m02-klanten-en-projecten.md)
> **Module in v1:** [klanten](../../../../v1/modules/klanten/klanten/klanten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

Een teamlid opent een klant en ziet op een kaart wie het is en wat er loopt: laatste contact, integrator en eindklanten, projectstand per locatie, inkoop per project, de laatste tickets en de klantreis. Wat iemand ziet, hangt af van zijn rechten; geld alleen voor wie dat mag.

## Vervangt uit v1

- KLA-02 - Klantprofiel in Command
- KLA-03 - Laatste contact: mail, agenda en todo's
- KLA-05 - Integrator en eindklanten op het profiel
- KLA-06 - Projectstand per locatie op het profiel
- KLA-07 - Inkoop per project op het profiel
- KLA-08 - Klantreis
- KLA-27 - Klantkaart van het team
- KLA-28 - Vorm: de laatste vijf tickets

## Stand in v1

Het profiel in Command, het laatste contact, de integrator en de klantreis staan aan. De klantkaart van het team, de vorm met de laatste vijf tickets en de projectstand staan achter de flag `werk` (false); de bron van de inkoop hangt af van `werk.schrijver` (false).

## Wat anders moet dan in v1

- Gaat mee zoals het is; klanten is een kernmodule die bijna elke module leest (afbakening).
- Het deel van KLA-07 over het lezen van de inkoop zelf hoort sinds 21 december 2026 bij orders-en-po (ORD-04); hier blijft alleen het blok op de kaart.
- `knelpunt 1: Twee klantkaarten met verschillende inhoud en rechten`
- `knelpunt 2: Eindklanten verschillend geteld`
- `knelpunt 12: Rechten met een andere naam`
- `knelpunt 13: Een regel twee keer`
- `knelpunt 17: De klantreis per klant, niet per traject`

## Hangt af van

Projecten (de stand per locatie), Service (tickets en de vorm), Orders en PO (de inkoop), Offertes en Kansen (deals en offertes op het profiel), Facturen en Care (bedragen en de tier); de mail en de agenda voor het laatste contact.

## Open vragen

Gaan de twee klantkaarten van v1 (Command en het team) in v2 op in één kaart? De afbakening zegt "zoals het is"; knelpunt 1 noemt het verschil.
