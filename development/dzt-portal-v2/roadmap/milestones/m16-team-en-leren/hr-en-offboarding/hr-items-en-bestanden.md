# Feature: HR: items, bestanden en plus- en minpunten bijhouden

> **Status:** gepland
> **Milestone:** [Milestone 16: Team en leren](../m16-team-en-leren.md)
> **Module in v1:** [HR en offboarding](../../../../v1/modules/team-en-leren/hr-en-offboarding/hr-en-offboarding.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Team en leren](../../../afbakening/team-en-leren.md)

## Wat de gebruiker kan

De eigenaar voegt in een HR-map items toe in een van de mappen, wijzigt ze, zet ze op klaar, haalt ze weg en zet ze terug. Bij een item hoort een optioneel bestand. Plus- en minpunten hebben een eigen map met een categorie. Claude leest en schrijft in HR in het eigen gesprek van de eigenaar en met een script is een map te vullen of zijn punten over te zetten.

## Vervangt uit v1

- HRO-05 - Een item toevoegen
- HRO-06 - Een item wijzigen of op klaar zetten
- HRO-07 - Een item weghalen en terugzetten
- HRO-08 - Een bestand bij een item
- HRO-09 - Plus- en minpunten
- HRO-11 - Claude leest en schrijft in HR
- HRO-12 - Een map vullen of punten overzetten met een script

## Stand in v1

De schermen staan aan voor de eigenaar. Claude werkt alleen via de lokale MCP; de scripts draaien op de opdrachtregel.

## Wat anders moet dan in v1

- De afbakening besloot: HR gaat mee zoals het is, alleen voor de eigenaar.
- knelpunt 8: De keuring op BSN en IBAN zit alleen in de MCP-tool
- knelpunt 9: Bestanden staan in de database
- knelpunt 10: Een map kan niet weg
- knelpunt 11: De scripts gaan uit van de eigenaar op 127.0.0.1

## Hangt af van

HR: een map per medewerker met gegevens en harde cijfers (deze milestone). Voor Claude: de MCP van de eigenaar.

## Open vragen

Geen.
