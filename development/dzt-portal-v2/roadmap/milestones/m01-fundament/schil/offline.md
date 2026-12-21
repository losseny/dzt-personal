# Feature: Offline lezen en werken

> **Status:** gepland
> **Milestone:** [Milestone 1: Het fundament](../m01-fundament.md)
> **Module in v1:** [Schil](../../../../v1/modules/schil-en-home/schil/schil.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md)

## Wat de gebruiker kan

Een gebruiker leest zonder verbinding wat hij eerder opende, ook bewaarde kennisartikelen. Wat hij offline in Uren of Service invoerde, gaat de wachtrij uit zodra er weer verbinding is, ook vanuit een andere module. De kopieën worden gewist bij een ander account, als de schakelaar uit gaat of als de toegang weg is.

## Vervangt uit v1

- SCH-34 - Offline lezen: een kopie van antwoorden op het toestel
- SCH-35 - Kopieën wissen bij een ander account, de schakelaar uit of geen toegang
- SCH-36 - Kennisartikelen offline bewaren
- SCH-37 - De wachtrijen van Uren en Service versturen vanuit een andere module
- SCH-38 - De schil offline: de pagina en haar onderdelen uit een cache

## Stand in v1

Achter de flag `portaal.offline` (false); het wissen van kopieën staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: de schil gaat mee, maar anders. In v2 krijgt elk van de drie portalen een eigen schil op gedeelde bouwstenen.
- knelpunt 11: Het filter op gevoelige velden werkt op de naam van het veld
- knelpunt 12: Gedeelde opslag
- knelpunt 13: Vier manieren van offline op één adres
- knelpunt 14: Onthouden in het geheugen van de werker

## Hangt af van

Uren (Milestone 3), Service (Milestone 4), de kennisbank van Learning (Milestone 16); Home op het toestel (Milestone 6).

## Open vragen

Geen.
