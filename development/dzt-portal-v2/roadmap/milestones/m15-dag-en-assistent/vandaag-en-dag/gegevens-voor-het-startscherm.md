# Feature: De gegevens achter het startscherm en de autostand

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Vandaag en dag](../../../../v1/modules/command-kantoor-en-assistent/vandaag-en-dag/vandaag-en-dag.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Het startscherm krijgt van de dag de voorstellen uit Open, de opening per moment, het dagplan met de regels op locatie, de gegevens voor vertrek, naar huis en Flitsmeister. Ook de gegevens van de autostand komen van de dag. Ingesproken tekst wordt verbeterd voor de microfoon van het Kantoor.

## Vervangt uit v1

- VND-61 - Voorstellen uit Open voor het startscherm
- VND-62 - De opening per moment
- VND-63 - Het dagplan en de regels op locatie
- VND-64 - Vertrek, naar huis, Flitsmeister en hoe vaak verversen
- VND-65 - De gegevens van de autostand
- VND-67 - Spraak verbeteren

## Stand in v1

Aan; Flitsmeister alleen op Android.

## Wat anders moet dan in v1

- De afbakening besloot: Vandaag en dag gaat mee, maar anders. In v1 is het grotendeels gebouwd rond de dag van de eigenaar.
- Command heeft in v2 geen eigen app meer; het startscherm gaat op in het algemene portaal (afbakening Command).
- knelpunt 1: Alles voor één persoon
- knelpunt 5: Een kring tussen Open, het Kantoor en de dag
- knelpunt 20: Code van `jedag.js` die niet in beeld komt
- knelpunt 21: Namen hard in `jedag.js`

## Hangt af van

Het startscherm en de autostand (command, deze milestone) en de microfoon van het Kantoor (kantoor-motor).

## Open vragen

Geen.
