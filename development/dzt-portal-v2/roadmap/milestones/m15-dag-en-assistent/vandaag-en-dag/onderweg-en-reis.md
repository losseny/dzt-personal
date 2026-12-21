# Feature: Onderweg: weer, verkeer, rit en reis

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Vandaag en dag](../../../../v1/modules/command-kantoor-en-assistent/vandaag-en-dag/vandaag-en-dag.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

De eigenaar ziet het weer thuis en op de bestemming, het verkeer en de vertrektijd, navigeert met een kaartje van de bestemming, laat de rit volgen, meldt ter plaatse of weg en gaat naar huis. Bij een reis staan hotel, huurauto, vlucht en de reisbijlage klaar.

## Vervangt uit v1

- VND-29 - Het weer thuis en op de bestemming
- VND-30 - Verkeer, vertrektijd en het budget voor Google Routes
- VND-38 - Navigeer en het kaartje van de bestemming
- VND-39 - Volg mijn rit
- VND-40 - Ter plaatse of weg
- VND-41 - Naar huis
- VND-42 - Reis: hotel, huurauto en vlucht
- VND-43 - De reisbijlage

## Stand in v1

Aan.

## Wat anders moet dan in v1

- De afbakening besloot: Vandaag en dag gaat mee, maar anders. In v1 is het grotendeels gebouwd rond de dag van de eigenaar.
- knelpunt 1: Alles voor één persoon
- knelpunt 2: Namen, adressen en domeinen in de code
- knelpunt 4: Veel staat in het geheugen van het proces
- knelpunt 14: Een raming als grens

## Hangt af van

Werknemers en locatie (de stand voor naar huis, deze milestone) en DZT Mail (de reisbijlage).

## Open vragen

Voor wie in het team komt dit in v2, nu het in v1 alleen voor de eigenaar is? Nog niet besloten.
