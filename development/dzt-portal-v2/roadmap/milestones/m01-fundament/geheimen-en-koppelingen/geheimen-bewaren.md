# Feature: Geheimen veilig bewaren

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [geheimen-en-koppelingen](../../../../v1/modules/platform/geheimen-en-koppelingen/geheimen-en-koppelingen.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Het portaal bewaart sleutels en wachtwoorden versleuteld op de server. Een module kan een geheim lezen, nagaan of het bestaat en wanneer het is geschreven. Een beheerder kan een geheim verwijderen.

## Vervangt uit v1

- GEH-01 - Een geheim versleuteld bewaren
- GEH-02 - Een geheim lezen
- GEH-03 - Nagaan of een geheim bestaat en wanneer het is geschreven
- GEH-04 - Een geheim verwijderen

## Stand in v1

Staat aan.

## Wat anders moet dan in v1

- Gaat mee, maar anders: de geheimenstore van v1 hangt aan Windows (afbakening).
- knelpunt 1: De store werkt alleen op Windows
- knelpunt 2: Niet te onderscheiden waarom een geheim ontbreekt
- knelpunt 3: Ontsleutelde waarden in het geheugen van het proces
- knelpunt 4: Elke koude lezing start een proces
- knelpunt 17: De zelftoets van de store staat niet in de keten
- knelpunt 21: Bestaan is alleen een bestand

## Hangt af van

Geen andere feature; de server en bijna elke koppeling lezen hieruit.

## Open vragen

Geen.
