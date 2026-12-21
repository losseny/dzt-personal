# Feature: Overzicht van de achtergrond en het gebruik van het AI-model

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [achtergrond-en-ai](../../../../v1/modules/platform/achtergrond-en-ai/achtergrond-en-ai.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

De eigenaar ziet op het scherm AI en automatisering welke achtergrondtaken draaien, hoe ze ervoor staan en hoeveel aanroepen en tokens het model per taak gebruikt. Elke aanroep van het model laat een meetregel achter.

## Vervangt uit v1

- ACH-09 - Modelaanroepen en tokens per taak tellen
- ACH-10 - De meetregel ai-meting in het serverlog
- ACH-13 - Het scherm AI en automatisering (Instellingen, Achtergrond)

## Stand in v1

Staat aan. Het scherm staat in Command onder Instellingen en is alleen voor de eigenaar; het leest alleen.

## Wat anders moet dan in v1

- Gaat mee, maar anders: het raamwerk voor achtergrondtaken, de weg naar het AI-model, het namenfilter en push horen bij de kern eronder (afbakening).
- knelpunt 9: Een aanroep van het model buiten een ronde wordt nergens bewaard
- knelpunt 10: De meting van het model staat alleen in het serverlog
- knelpunt 12: Het scherm leest alleen

## Hangt af van

Terugkerende taken op de achtergrond; de weg naar het AI-model.

## Open vragen

Geen.
