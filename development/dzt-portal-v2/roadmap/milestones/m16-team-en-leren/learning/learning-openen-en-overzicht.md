# Feature: Learning openen: toegang, navigatie, uitleg en het overzicht

> **Status:** gepland
> **Milestone:** [Milestone 16: Team en leren](../m16-team-en-leren.md)
> **Module in v1:** [Learning](../../../../v1/modules/team-en-leren/learning/learning.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Team en leren](../../../afbakening/team-en-leren.md)

## Wat de gebruiker kan

Een stagiair of lerende opent Learning, krijgt de eerste keer uitleg en vindt Hulp en uitleg. Het overzicht toont waar de lerende staat. Learning is ook zonder verbinding te gebruiken als de offline-stand van het portaal aan staat.

## Vervangt uit v1

- LRN-01 - Toegang tot Learning
- LRN-02 - De schil en de navigatie
- LRN-03 - Uitleg bij de eerste keer en Hulp en uitleg
- LRN-04 - Learning zonder verbinding
- LRN-05 - Het overzicht lezen

## Stand in v1

Achter de flag `learning` (beginwaarde false). Zonder verbinding werkt het alleen met de offline-stand van het portaal.

## Wat anders moet dan in v1

- De afbakening besloot: Learning gaat mee zoals het is.
- knelpunt 5: Het agent-account telt in de poort als eigenaar
- knelpunt 11: `inLearning` woont in `learning/stof.mjs`

## Hangt af van

De schil van het portaal, het inloggen en de offline-stand van het portaal.

## Open vragen

Geen.
