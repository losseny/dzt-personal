# Feature: De documentatiemap in Google Drive

> **Status:** gepland
> **Milestone:** [Milestone 9: Rond de projecten: documenten, uitvoering en verslagen](../m09-rond-projecten.md)
> **Module in v1:** [Project-documenten](../../../../v1/modules/werk/project-documenten/project-documenten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Voor een lopend project zonder Drive-map maakt het team met een knop een documentatiemap uit het sjabloon; het project krijgt de link naar die map. Met de schakelaar aan gebeurt dat vanzelf bij een nieuw project. Een beheerder zet de schakelaar op uit, schaduw of aan.

## Vervangt uit v1

- PDO-07 - De documentatiemap maken met de knop
- PDO-08 - De documentatiemap vanzelf bij een nieuw project
- PDO-09 - De schakelaar van de documentatiemap zetten

## Stand in v1

De knop staat aan. Het vanzelf maken staat achter de instelling `project_docmap` (uit, schaduw, aan); de schakelaar is een opdracht op de server.

## Wat anders moet dan in v1

- De afbakening besloot: Project-documenten gaat mee zoals het is, in het algemene portaal.
- knelpunt 4: Projecten uit de schaduw krijgen nooit vanzelf een map
- knelpunt 5: Twee projecten met dezelfde naam bij dezelfde klant delen een map
- knelpunt 6: De sjabloonmap staat vast in de code

## Hangt af van

Documenten van een project koppelen en lezen (deze module) en de toegang tot Google Drive (milestone 1).

## Open vragen

Geen.
