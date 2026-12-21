# Feature: Ketens bekijken en stappen bijwerken

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Regels en ketens](../../../../v1/modules/command-kantoor-en-assistent/regels-en-ketens/regels-en-ketens.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 1)

## Wat de gebruiker kan

De eigenaar ziet het overzicht van de ketens met de volgende stap en de kleur van elke keten. De afgevinkte stappen sinds een datum zijn op te vragen. De eigenaar vinkt een stap af, maakt een stap huidig en rondt een keten af.

## Vervangt uit v1

- RGL-16 - Ketens lezen met een geheugen van vijf minuten
- RGL-17 - De volgende stap en de kleur van een keten
- RGL-18 - Het overzicht van de ketens ophalen
- RGL-19 - Afgevinkte stappen sinds een datum
- RGL-20 - Het scherm Ketens
- RGL-21 - Een stap afvinken
- RGL-22 - Een stap huidig maken
- RGL-23 - Een keten afronden

## Stand in v1

Aan; het scherm Ketens wordt doorgestuurd, zodat de knop Afronden op een doorgestuurd scherm staat.

## Wat anders moet dan in v1

- De afbakening besloot: de ketens gaan mee, met de redenering van eis 1 (herzien op 21 december 2026, voorstel van Claude).
- knelpunt 1: De ketens staan in de vorm van Notion
- knelpunt 3: Staat in het geheugen van het proces
- knelpunt 6: De soort stap wordt herkend aan woorden in de naam
- knelpunt 12: Het scherm Ketens bestaat nog maar wordt doorgestuurd
- knelpunt 13: Een gepauzeerde keten kan worden afgerond
- knelpunt 14: Twee poorten met een andere foutcode

## Hangt af van

De ketens in de eigen database (deze milestone) en Vandaag (de ketens als zaken).

## Open vragen

De afbakening laat open dat er over de ketens nog anders kan worden beslist.
