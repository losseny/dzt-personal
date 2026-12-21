# Feature: Het vertrekadres en de km uit de route

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Ritten en reiskosten](../../../../v1/modules/uren-en-reizen/ritten-en-reiskosten/ritten-en-reiskosten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker zet zijn eigen vertrekadres. Het portaal vraagt een route bij een routedienst en stelt daaruit de km voor. Iedere ingelogde gebruiker voor het vertrekadres; medewerker met eigen ritten voor de route.

## Vervangt uit v1

- RIT-11 - Het eigen vertrekadres
- RIT-12 - Km uit de route
- RIT-13 - Een route vragen bij de routedienst

## Stand in v1

Alles staat aan; de routeberekening werkt met een sleutel van de routedienst.

## Wat anders moet dan in v1

- De afbakening besloot: Ritten en reiskosten gaat mee zoals het is; de module hangt aan Uren (het reisuur bij een klantuur).
- knelpunt 2: Een rit bewaart niet waar hij begon of hoe de km zijn bepaald
- knelpunt 3: Cache en daglimiet van de routeberekening staan in het geheugen
- knelpunt 4: Ritten nalopen kan de daglimiet opmaken
- knelpunt 5: Terug is heen bij hetzelfde eindpunt
- knelpunt 19: De stagiair en de routeberekening

## Hangt af van

De geheimen voor de sleutel van de routedienst.

## Open vragen

Geen.
