# Feature: De Strategy board en zijn tips

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-motor](../../../../v1/modules/command-kantoor-en-assistent/kantoor-motor/kantoor-motor.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 9); [assistent](../../../assistent.md)

## Wat de gebruiker kan

De eigenaar legt een vraag voor aan de Board. De Strategy board maakt tips; de eigenaar leest ze en kiest Maak todo of Niet nu.

## Vervangt uit v1

- KTM-18 - De Board
- KTM-44 - Tips van de Strategy board maken
- KTM-45 - Tips lezen, Maak todo en Niet nu

## Stand in v1

Uit: de Board staat achter `kantoor.motor`, de tips achter `board.tips` (beide uit).

## Wat anders moet dan in v1

- De afbakening besloot: het Kantoor gaat mee, maar anders. De admin-agent volgt het Kantoor met Chief op (eis 9).
- knelpunt 6: Code die niet draait
- knelpunt 13: Een tip wordt per dag één keer geprobeerd

## Hangt af van

De motor (deze milestone) en de todo's (vandaag-en-dag).

## Open vragen

Geen.
