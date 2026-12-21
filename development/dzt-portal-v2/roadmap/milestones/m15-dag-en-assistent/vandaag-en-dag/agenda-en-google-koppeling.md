# Feature: De agenda en de Google-koppeling

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Vandaag en dag](../../../../v1/modules/command-kantoor-en-assistent/vandaag-en-dag/vandaag-en-dag.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Elke medewerker koppelt de eigen Google-agenda. Het portaal leest de agenda, zet met Potlood en Plan in agenda een item erin en vindt vrije momenten. Een beheerder stelt de Google-client in en ruimt de oude koppeling op.

## Vervangt uit v1

- VND-54 - De agenda lezen
- VND-55 - Een Google-koppeling per medewerker
- VND-56 - Potlood en Plan in agenda
- VND-57 - Vrije momenten
- VND-58 - De Google-client instellen en de oude koppeling

## Stand in v1

Aan; de koppeling per medewerker met de Web-client, het instellen via de opdrachtregel.

## Wat anders moet dan in v1

- De afbakening besloot: Vandaag en dag gaat mee, maar anders. In v1 is het grotendeels gebouwd rond de dag van de eigenaar.
- knelpunt 15: `agenda.mjs` doet meer dan agenda

## Hangt af van

De geheimen (geheimen-en-koppelingen); ketens (Plan dit), het kantoorscherm en de locatie gebruiken de agenda.

## Open vragen

Geen.
