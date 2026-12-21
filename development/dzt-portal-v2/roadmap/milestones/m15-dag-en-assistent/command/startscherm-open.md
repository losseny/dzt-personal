# Feature: Het startscherm met voorstellen, het moment en de meeting

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Command](../../../../v1/modules/command-kantoor-en-assistent/command/command.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

De eigenaar begint de dag op een startscherm met voorstellen om af te handelen, een opening per moment van de dag, het dagplan met de voorbereiding op locatie, het weekbericht en de bundel. Voor en na een meeting staat klaar wat erbij hoort.

## Vervangt uit v1

- CMD-30 - Het startscherm Open van de eigenaar
- CMD-31 - Voorstellen op het startscherm
- CMD-32 - Een voorstel afhandelen
- CMD-33 - De momentkaart: de opening per moment
- CMD-34 - Het dagplan en de voorbereiding op locatie
- CMD-35 - Het weekbericht en de bundel
- CMD-36 - Een meeting vooraf en na afloop
- CMD-45 - Het gesprek op het startscherm filteren

## Stand in v1

Aan op app.; op het portaal wordt het startscherm doorgestuurd naar Home. Notities en Maak todo's bij een meeting zijn uit beeld; het gesprek filteren is uit beeld.

## Wat anders moet dan in v1

- De afbakening besloot: Command wordt samengevoegd. In v2 is er geen eigen app: de schermen gaan op in het algemene portaal, achter rechten.
- knelpunt 4: Namen in de code
- knelpunt 8: Code die niet meer in beeld komt
- knelpunt 13: Het startscherm hangt aan veel bronnen van andere modules

## Hangt af van

Vandaag en dag (Open, het moment, de dag, de voorbereiding) en kantoor-motor (Chief) in deze milestone; Home.

## Open vragen

Wordt het startscherm van de eigenaar in v2 een deel van Home of een eigen scherm achter rechten? Nog niet besloten.
