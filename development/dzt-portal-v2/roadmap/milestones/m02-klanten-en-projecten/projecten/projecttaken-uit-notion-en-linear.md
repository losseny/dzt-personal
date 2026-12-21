# Feature: Projecttaken uit Notion en Linear

> **Status:** gepland
> **Milestone:** [Milestone 2: Klanten en projecten](../m02-klanten-en-projecten.md)
> **Module in v1:** [Projecten](../../../../v1/modules/werk/projecten/projecten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Projecttaken gaan heen en terug met de database Projecttaken in Notion. De oude projecttaken uit Linear zijn eenmalig in te lezen.

## Vervangt uit v1

- PRJ-33 - Projecttaken uitwisselen met Notion
- PRJ-34 - De import van projecttaken uit Linear

## Stand in v1

Notion staat achter de vlag `projecttaken.notion` (beginwaarde uit); de import uit Linear gaat dicht zodra de vlag `werk` aan staat.

## Wat anders moet dan in v1

- De afbakening besloot: Projecten gaat mee zoals het is, in het algemene portaal. Het is een kernmodule; veel andere modules hangen eraan.
- knelpunt 7: Staat in het geheugen van het proces

## Hangt af van

Projecttaken (deze module) en de geheimen voor Notion (milestone 1).

## Open vragen

Gaat het uitwisselen met Notion mee nu de gegevens uit Notion verhuizen en de functionaliteit van het Notion-archief niet meegaat (afbakening).
