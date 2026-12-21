# Feature: Licenties uit de mail lezen en koppelen

> **Status:** gepland
> **Milestone:** [Milestone 9: Rond de projecten: documenten, uitvoering en verslagen](../m09-rond-projecten.md)
> **Module in v1:** [Project-uitvoering](../../../../v1/modules/werk/project-uitvoering/project-uitvoering.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Elk uur leest het portaal de licentiepapieren van Milestone uit de mail en legt per SLC een licentierij vast, gekoppeld aan klant en project. Per SLC is één rij actueel; een recent agreement zet de digitale inkoopregel vanzelf op binnen. De Care-melding van Milestone vult de einddatum in plaats van een ticket te worden. Een beheerder kan de ronde droog laten lopen.

## Vervangt uit v1

- PUI-41 - Licenties uit de mail lezen: de licentieronde
- PUI-42 - Klant en project koppelen aan een SLC
- PUI-43 - Welke licentierij actueel is
- PUI-44 - Licentie vanzelf binnen
- PUI-50 - De Care-melding van Milestone
- PUI-51 - De droogloop van de licentieronde

## Stand in v1

De ronde staat aan zonder vlag; vanzelf binnen staat achter het beleid `orders.inkoopstatus`. De droogloop is een commando.

## Wat anders moet dan in v1

- De afbakening besloot: Project-uitvoering gaat mee zoals het is, in het algemene portaal.
- knelpunt 9: Staat in het geheugen van het proces
- knelpunt 10: De DKIM-controle staat klaar maar weigert niets
- knelpunt 11: Namen en adressen hard in de code
- knelpunt 15: Een quote met meer SLC's wordt overgeslagen

## Hangt af van

De mail van de eigenaar (DZT Mail, milestone 13), inkooporders (Sales, milestone 11) en de supportintake (Service, milestone 4) voor de Care-melding.

## Open vragen

Geen.
