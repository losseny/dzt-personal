# Feature: Onderweg: vertrekken, de autostand en naar huis

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Command](../../../../v1/modules/command-kantoor-en-assistent/command/command.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

De eigenaar rondt af en vertrekt, gebruikt in de auto de autostand, laat de rit volgen, krijgt de weg naar huis en opent Flitsmeister bij vertrek.

## Vervangt uit v1

- CMD-37 - Afronden en vertrekken
- CMD-38 - De autostand
- CMD-39 - Volg mijn rit
- CMD-40 - Naar huis
- CMD-41 - Flitsmeister bij vertrek

## Stand in v1

Aan; Praat in de autostand is uit beeld. Flitsmeister alleen op Android.

## Wat anders moet dan in v1

- De afbakening besloot: Command wordt samengevoegd. In v2 is er geen eigen app: de schermen gaan op in het algemene portaal, achter rechten.
- knelpunt 4: Namen in de code
- knelpunt 11: Staat in het geheugen
- knelpunt 13: Het startscherm hangt aan veel bronnen van andere modules

## Hangt af van

Vandaag en dag (vertrek, rit, naar huis en de gegevens van de autostand) en werknemers-en-locatie (de stand voor naar huis).

## Open vragen

Geen.
