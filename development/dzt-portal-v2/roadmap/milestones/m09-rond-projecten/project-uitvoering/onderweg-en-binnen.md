# Feature: Onderweg en Binnen

> **Status:** gepland
> **Milestone:** [Milestone 9: Rond de projecten: documenten, uitvoering en verslagen](../m09-rond-projecten.md)
> **Module in v1:** [Project-uitvoering](../../../../v1/modules/werk/project-uitvoering/project-uitvoering.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het team ziet wat besteld is en nog binnen moet komen, met de losse pakketten uit verzendmails. Wie een pakket ontvangt, vinkt het af met een foto; een digitale regel gaat zonder foto op binnen. Binnen is binnen een week terug te zetten en losse pakketten zijn aan een inkoopregel te hangen. Bij Binnen krijgen de projectleider, de uitvoerder en de eigenaar een melding.

## Vervangt uit v1

- PUI-33 - Onderweg lezen
- PUI-34 - Binnen afvinken met foto
- PUI-35 - Een licentie binnen zonder foto
- PUI-36 - Binnen ongedaan maken
- PUI-37 - Een los pakket koppelen of weghalen
- PUI-38 - De foto van Binnen openen
- PUI-39 - De verzendmail op Onderweg
- PUI-40 - Melding bij Binnen: belletje en push

## Stand in v1

Achter de flag `werk` (beginwaarde uit). De verzendmail staat achter het beleid `ontvangst.verzendmail` in de schaduw; de melding bij Binnen staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: Project-uitvoering gaat mee zoals het is, in het algemene portaal.
- knelpunt 1: Drie manieren om de eigenaar te herkennen
- knelpunt 2: Verschillende sloten per onderdeel
- knelpunt 3: De stagiair en Onderweg
- knelpunt 4: Gegevens uit de schaduw zichtbaar

## Hangt af van

Inkooporders (Sales, milestone 11), DZT Mail voor de verzendmails (milestone 13) en de meldingen in het belletje (milestone 6).

## Open vragen

Geen.
