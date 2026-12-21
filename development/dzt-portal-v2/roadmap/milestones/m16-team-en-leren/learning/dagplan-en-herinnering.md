# Feature: Het dagplan van de stagiair en de herinnering

> **Status:** gepland
> **Milestone:** [Milestone 16: Team en leren](../m16-team-en-leren.md)
> **Module in v1:** [Learning](../../../../v1/modules/team-en-leren/learning/learning.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Team en leren](../../../afbakening/team-en-leren.md)

## Wat de gebruiker kan

Een stagiair op stage krijgt een dagplan met taken, vinkt een taak af en pakt een taak uit de stagepool op; het dagplan geeft urenvoorstellen. De begeleider voegt taken toe of haalt ze weg. De stagiair zet herinneringen op de eigen telefoon aan of uit; een ronde stuurt die herinneringen.

## Vervangt uit v1

- LRN-22 - Het dagplan van de stagiair
- LRN-23 - Een taak van het dagplan afvinken
- LRN-24 - De begeleider voegt taken toe of haalt ze weg
- LRN-25 - Een taak uit de stagepool oppakken
- LRN-26 - Herinneringen op deze telefoon aan- en uitzetten
- LRN-27 - De herinneringsronde

## Stand in v1

Het dagplan staat aan voor wie op stage is. Herinneringen aanzetten kan alleen op `learning.dztechnologies.dev`; de herinneringsronde draait in de schaduw (flag `learning.push` false, `learning.push.schaduw` true).

## Wat anders moet dan in v1

- De afbakening besloot: Learning gaat mee zoals het is.
- knelpunt 2: Namen van collega's in teksten en regels
- knelpunt 6: De herinnering aanzetten kan alleen op het eigen adres
- knelpunt 17: Werkdagen zonder feestdagen

## Hangt af van

Service (Milestone 4) voor de stagepool en het werk; Uren (Milestone 3) voor de urenvoorstellen; Je dag in Profiel en team (deze milestone) toont het dagplan; de pushmeldingen van het portaal.

## Open vragen

Geen.
