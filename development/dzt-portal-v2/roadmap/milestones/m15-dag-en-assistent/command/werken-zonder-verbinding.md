# Feature: Werken zonder verbinding

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Command](../../../../v1/modules/command-kantoor-en-assistent/command/command.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Een gebruiker leest zonder verbinding uit een kopie op het toestel en maakt wijzigingen die in een wachtrij komen. Bij verbinding gaan ze mee; wat niet lukt, staat onder Niet verwerkt. Gegevens zijn klaar te zetten voor onderweg.

## Vervangt uit v1

- CMD-21 - Lokale kopie per gebruiker
- CMD-22 - Lezen zonder verbinding
- CMD-23 - Wachtrij voor wijzigingen
- CMD-24 - Synchroniseren en Niet verwerkt
- CMD-26 - Klaarzetten voor onderweg
- CMD-27 - Servicewerker: de schil zonder verbinding

## Stand in v1

Aan op app.; op het portaal bewaart Command niets en registreert hij geen servicewerker.

## Wat anders moet dan in v1

- De afbakening besloot: Command wordt samengevoegd. In v2 is er geen eigen app: de schermen gaan op in het algemene portaal, achter rechten.
- knelpunt 6: Twee termijnen voor dezelfde kopie
- knelpunt 7: Offline alleen op app., terwijl app. naar het portaal doorstuurt
- knelpunt 9: Oude namen
- knelpunt 10: Een toets die de vorm toetst, niet de inhoud

## Hangt af van

De modules die haken voor offline gebruiken (mail-kern, notities, uren, ritten, declaraties, werklijst).

## Open vragen

Geen.
