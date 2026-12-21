# Feature: Oude adressen en schermen komen in het portaal uit

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Command](../../../../v1/modules/command-kantoor-en-assistent/command/command.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Wie een oud adres of scherm van Command opent (app., uren. of `/command`), komt op de juiste plek in het portaal uit.

## Vervangt uit v1

- CMD-12 - Schermen doorsturen naar hun plek in het portaal
- CMD-13 - Van app. naar het portaal bij de start
- CMD-14 - Command als module op `/command`
- CMD-15 - Het oude adres uren. naar app.

## Stand in v1

Aan. Command draait op het portaal als module op `/command`, alleen voor de eigenaar; schermen worden doorgestuurd naar hun plek.

## Wat anders moet dan in v1

- De afbakening besloot: Command wordt samengevoegd. In v2 is er geen eigen app: de schermen gaan op in het algemene portaal, achter rechten.
- knelpunt 5: Drie lijsten van schermen
- knelpunt 15: Het manifest start op `/`, ook voor Command op het portaal

## Hangt af van

De schermen in het portaal waar naartoe wordt doorgestuurd, uit de andere milestones.

## Open vragen

Geen.
