# Feature: HR: een map per medewerker met gegevens en harde cijfers

> **Status:** gepland
> **Milestone:** [Milestone 16: Team en leren](../m16-team-en-leren.md)
> **Module in v1:** [HR en offboarding](../../../../v1/modules/team-en-leren/hr-en-offboarding/hr-en-offboarding.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Team en leren](../../../afbakening/team-en-leren.md), [drie-portalen.md](../../../drie-portalen.md) (vraag 3: de schermen van de eigenaar in het algemene portaal, afgeschermd met rechten)

## Wat de gebruiker kan

De eigenaar ziet een overzicht van de HR-mappen, maakt een map voor een medewerker en opent die. In de map staan de gegevens van de medewerker, ook contracturen en verlofrecht, die de eigenaar wijzigt. Per map staan harde cijfers uit andere modules en de stand op één regel. Alleen de eigenaar ziet HR in het menu en komt erbij.

## Vervangt uit v1

- HRO-01 - Het overzicht van de HR-mappen
- HRO-02 - Een map maken
- HRO-03 - Een map openen
- HRO-04 - De gegevens van een medewerker wijzigen
- HRO-10 - De harde cijfers en de stand op één regel
- HRO-13 - HR in het menu en de toegang

## Stand in v1

Alles staat aan in het portaal op `/#hr`, alleen voor de eigenaar; de agent komt er nooit bij.

## Wat anders moet dan in v1

- De afbakening besloot: HR gaat mee zoals het is, alleen voor de eigenaar.
- knelpunt 3: Namen in de code
- knelpunt 4: De poort van HR en Offboarding leent een functie uit Fit
- knelpunt 6: De cijfers lezen bij elke aanvraag alles opnieuw
- knelpunt 7: Een bron van de cijfers die faalt, valt stil weg
- knelpunt 10: Een map kan niet weg
- knelpunt 12: De HR-schermen staan in het bestand van Home

## Hangt af van

De bronnen van de cijfers: Uren (Milestone 3), Service (Milestone 4), projecten, Profiel en team met het seizoen, Learning en de check-in. Verlof leest de contracturen en het verlofrecht uit deze map. De toegang van de eigenaar en het tweede slot van de eigenaar.

## Open vragen

Hoe met bewaartermijnen van HR-gegevens wordt omgegaan, staat niet in de code (knelpunt 10).
