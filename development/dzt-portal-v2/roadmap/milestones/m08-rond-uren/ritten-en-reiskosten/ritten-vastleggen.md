# Feature: Ritten vastleggen

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Ritten en reiskosten](../../../../v1/modules/uren-en-reizen/ritten-en-reiskosten/ritten-en-reiskosten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker legt per afspraak of per dag vast hoe hij reisde, waarmee betaald is en hoeveel km hij reed, wijzigt of haalt een rit weg zolang de week open is en ziet vooraf de km-vergoeding. Hij koppelt parkeerbonnen aan een rit, loopt zijn ritten na tegen zijn agenda en schrijft ritten zonder verbinding. Medewerker en stagiair; wie het overzicht mag zien leest de ritten van een ander.

## Vervangt uit v1

- RIT-01 - Ritten van een periode lezen
- RIT-02 - Een rit vastleggen
- RIT-03 - Een rit wijzigen
- RIT-04 - Een rit weghalen
- RIT-05 - Reizen per dag in Mijn uren van Command
- RIT-06 - Het ritvenster in Command
- RIT-07 - Voorbeeld van de km-vergoeding
- RIT-08 - Parkeerbonnen bij een rit
- RIT-09 - Ritten offline in de wachtrij van Command
- RIT-10 - Ritten nalopen

## Stand in v1

Lezen, vastleggen, wijzigen, weghalen, het km-voorbeeld, parkeerbonnen en Ritten nalopen staan aan. Reizen per dag in Mijn uren, het ritvenster en de wachtrij zitten in Command en zijn doorgestuurd; het ritvenster opent nog vanaf Open.

## Wat anders moet dan in v1

- De afbakening besloot: Ritten en reiskosten gaat mee zoals het is; de module hangt aan Uren (het reisuur bij een klantuur).
- knelpunt 1: Een rit kan op drie manieren ontstaan, met verschillende regels
- knelpunt 2: Een rit bewaart niet waar hij begon of hoe de km zijn bepaald
- knelpunt 4: Ritten nalopen kan de daglimiet opmaken
- knelpunt 14: Dezelfde lijsten op drie plekken
- knelpunt 15: Weghalen zonder versie
- knelpunt 16: Code die alleen via doorgestuurde schermen bereikbaar is

## Hangt af van

De weekroute van Uren en De reis bij een klantuur (Milestone 3); Het vertrekadres en de route (deze milestone).

## Open vragen

Geen.
