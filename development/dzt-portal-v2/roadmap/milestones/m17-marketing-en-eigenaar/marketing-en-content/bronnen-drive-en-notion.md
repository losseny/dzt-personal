# Feature: Bronnen van buiten: video's uit Drive en de import uit Notion

> **Status:** gepland
> **Milestone:** [m17-marketing-en-eigenaar.md](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [marketing-en-content.md](../../../../v1/modules/marketing/marketing-en-content/marketing-en-content.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening marketing](../../../afbakening/marketing.md); [eisen.md](../../../eisen.md), eis 1 en eis 2

## Wat de gebruiker kan

De eigenaar ziet in Marketing een lijst van video's uit een map in Google Drive. Bestaande posts uit Notion kunnen in één keer worden overgezet met een import, die een beheerder op de server start.

## Vervangt uit v1

- MKT-17 - Video's uit Google Drive
- MKT-18 - Import uit Notion

## Stand in v1

De video's uit Drive staan achter de flag `marketing` en vragen de Drive-koppeling. De import staat aan als commando en draait nooit in een ronde.

## Wat anders moet dan in v1

- Afbakening: de module gaat mee zoals ze is, in het algemene portaal.
- knelpunt 3: Vaste waarden in de code.
- knelpunt 9: Staat in het geheugen van het proces.
- knelpunt 11: Geen audit in de Content Hub en de import.
- knelpunt 18: De import koppelt de auteur op voornaam.

## Hangt af van

De Drive-koppeling (dezelfde als de back-up); de Notion-client; [posts-schrijven.md](posts-schrijven.md); [resultaten-en-pilaren.md](resultaten-en-pilaren.md) voor de pilaren.

## Open vragen

Of de import uit Notion in v2 nog nodig is, staat niet in de afbakening.
