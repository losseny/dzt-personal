# Feature: Werken zonder verbinding

> **Status:** gepland
> **Milestone:** [Milestone 4: Service](../m04-service.md)
> **Module in v1:** [Werk-scherm](../../../../v1/modules/werk/werk-scherm/werk-scherm.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het team zet een project op het toestel en leest het zonder verbinding; Mijn werk staat ook op het toestel. Wijzigingen wachten in een wachtrij en gaan mee zodra de verbinding terug is, met een keuze bij een botsing in de documentatie. Een balk toont dat het toestel offline is; wat op het toestel staat, wordt ververst en opgeruimd, ook bij een ander account.

## Vervangt uit v1

- WSC-15 - Een project offline beschikbaar maken, vernieuwen of weghalen
- WSC-16 - Lezen zonder verbinding: de kopie
- WSC-17 - Mijn werk op het toestel
- WSC-18 - Schrijven zonder verbinding: de wachtrij
- WSC-19 - De wachtrij versturen
- WSC-20 - Een botsing in de documentatie: Mijn versie of Hun versie
- WSC-21 - Wacht op verbinding en de offlinebalk
- WSC-22 - Verversen en opruimen van wat op het toestel staat
- WSC-23 - Een ander account of een account op slot op het toestel
- WSC-24 - De servicewerker: de schil zonder verbinding

## Stand in v1

Aan, zonder flag; Mijn werk op het toestel staat achter de flag `portaal.offline` (beginwaarde uit).

## Wat anders moet dan in v1

- De afbakening besloot: Werk-scherm wordt samengevoegd. In v2 is het geen eigen module; de schermen horen bij Service en Projecten.
- knelpunt 5: Drie offline-mechanismen naast elkaar
- knelpunt 6: Staat die alleen in het geheugen leeft
- knelpunt 7: Een 409 van de server voor een ander account lijkt op een botsing

## Hangt af van

De schil van Werk (deze module), Tickets vinden en lezen (Service) en de documentatie van de apparaten (Project-documenten, milestone 9).

## Open vragen

Geen.
