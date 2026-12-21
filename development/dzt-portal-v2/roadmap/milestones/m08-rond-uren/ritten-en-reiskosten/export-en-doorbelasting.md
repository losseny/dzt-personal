# Feature: Export voor de salarisadministratie en doorbelasten

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Ritten en reiskosten](../../../../v1/modules/uren-en-reizen/ritten-en-reiskosten/ritten-en-reiskosten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Admin en finance maken een export van ritten en bonnen voor de salarisadministratie, downloaden die als CSV en zetten hem op verwerkt. Ritten op een project gaan als reiskosten naar het factuurvoorstel.

## Vervangt uit v1

- RIT-18 - Door te belasten ritten voor het factuurvoorstel
- RIT-19 - Een export voor de salarisadministratie maken
- RIT-20 - De export als CSV en op verwerkt zetten

## Stand in v1

Alles staat aan. Het aanleveren aan het factuurvoorstel heeft geen scherm.

## Wat anders moet dan in v1

- De afbakening besloot: Ritten en reiskosten gaat mee zoals het is; de module hangt aan Uren (het reisuur bij een klantuur).
- knelpunt 6: "Zonder tarief" wordt op twee manieren geteld
- knelpunt 7: Te vergoeden in het overzicht is niet wat de export betaalt

## Hangt af van

Het maandoverzicht en de km-tarieven (deze milestone); Facturen (Milestone 5).

## Open vragen

Geen.
