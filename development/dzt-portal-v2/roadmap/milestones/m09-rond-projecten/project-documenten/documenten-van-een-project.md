# Feature: Documenten van een project koppelen en lezen

> **Status:** gepland
> **Milestone:** [Milestone 9: Rond de projecten: documenten, uitvoering en verslagen](../m09-rond-projecten.md)
> **Module in v1:** [Project-documenten](../../../../v1/modules/werk/project-documenten/project-documenten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het team hangt een document uit Google Drive aan een project of aan een projecttaak of ticket daarvan. Het zet de status, de versie of de titel. Iedereen in het team leest de documenten van een project en opent de eigen kopie die het portaal uit Drive haalt, ook als Drive niet bereikbaar is.

## Vervangt uit v1

- PDO-01 - De documenten van een project lezen
- PDO-02 - Een Drive-document koppelen
- PDO-03 - Status, versie of titel van een document wijzigen
- PDO-04 - De eigen kopie van een document openen
- PDO-05 - De kopieerronde uit Drive

## Stand in v1

Aan. De kopieerronde draait als taak `document-kopie`; voor koppelen is in het scherm van Werk geen formulier gevonden, wel de route.

## Wat anders moet dan in v1

- De afbakening besloot: Project-documenten gaat mee zoals het is, in het algemene portaal.
- Een offerte hoort bij Sales en is geen document van een project (zo weigert v1 het koppelen).
- knelpunt 1: De kopie volgt Drive niet vanzelf
- knelpunt 2: Een kopie in de stand `fout` of `te_groot` blijft staan
- knelpunt 3: Een link zonder Drive-id wordt bij elke koppeling een nieuw record
- knelpunt 19: Documentatie en documenten zijn twee aparte dingen

## Hangt af van

De projectpagina (Projecten, milestone 2) en de toegang tot Google Drive (geheimen en koppelingen, milestone 1).

## Open vragen

Geen.
