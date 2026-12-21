# Feature: Gedeelde bouwstenen voor de schermen

> **Status:** gepland
> **Milestone:** [Milestone 1: Het fundament](../m01-fundament.md)
> **Module in v1:** [Schil](../../../../v1/modules/schil-en-home/schil/schil.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Elke schil gebruikt dezelfde bouwstenen: elementen maken en vullen, een melding onderin, verzoeken aan de server met duidelijke fouten, een eigen bevestiging en tekstvraag, een slimme datumkiezer en de avatar met profielfoto of initialen.

## Vervangt uit v1

- SCH-05 - De bouwstenen van elke schil: `h`, `vul` en `toast`
- SCH-06 - De gedeelde `api`: verzoeken aan de server met duidelijke fouten
- SCH-07 - Eigen bevestiging en tekstvraag
- SCH-08 - Slimme datumkiezer
- SCH-10 - De avatar: profielfoto of initialen

## Stand in v1

Alles staat aan volgens de ontleding.

## Wat anders moet dan in v1

- De afbakening besloot: de schil gaat mee, maar anders. In v2 krijgt elk van de drie portalen een eigen schil op gedeelde bouwstenen.
- knelpunt 1: Eén bestand met veel onderwerpen
- knelpunt 10: Dezelfde gegevens meer keren opgehaald
- knelpunt 15: `h` met `html` vertrouwt op een afspraak

## Hangt af van

De server en Identiteit (deze milestone); de profielfoto van Profiel en team (Milestone 16).

## Open vragen

Geen.
