# Feature: Linear: spiegel, overstap en brug

> **Status:** gepland
> **Milestone:** [Milestone 4: Service](../m04-service.md)
> **Module in v1:** [Service](../../../../v1/modules/werk/service/service.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het portaal spiegelt de issues uit Linear en haalt hun bijlagen op. Op de overstapdag wordt het portaal de schrijver en gaat er een slot op Linear; andere schermen lezen daarna de tickets uit het portaal. De brug maakt van supportmail in Linear een ticket, de triagezeef filtert Linear en een beheerder vergelijkt het portaal met Linear.

## Vervangt uit v1

- SVC-54 - De Linear-spiegel
- SVC-55 - Bijlagen ophalen uit Linear
- SVC-56 - De overstap en het slot op Linear
- SVC-57 - De brug voor supportmail
- SVC-58 - Vergelijken met Linear
- SVC-59 - Lezers na de overstap
- SVC-60 - De triagezeef van Linear

## Stand in v1

De spiegel achter `werk`; de overstap alleen met de hand; de brug achter `werk.brug` (beginwaarde aan) en de triagezeef achter `cc.triage` (beginwaarde uit); vergelijken is een commando.

## Wat anders moet dan in v1

- De afbakening besloot: Service gaat mee, maar anders, in het algemene portaal. Het is een kernmodule.
- De afbakening besloot: de brug met Linear en de triage van Linear vervallen als Linear wordt opgezegd; de eigen intake van supportmail blijft.
- knelpunt 6: De brug leest elke ronde alles opnieuw
- knelpunt 13: De triagezeef staat nog in de server
- knelpunt 18: Bestanden in de omschrijving van de brug
- knelpunt 24: Schakelaars van de triagezeef zonder spoor

## Hangt af van

Tickets vinden en lezen (deze module).

## Open vragen

Wanneer Linear wordt opgezegd en welke delen van deze feature daarmee vervallen.
