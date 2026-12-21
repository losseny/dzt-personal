# Feature: Zoeken en Vraag DZT vanuit de kopbalk

> **Status:** gepland
> **Milestone:** [Milestone 1: Het fundament](../m01-fundament.md)
> **Module in v1:** [Schil](../../../../v1/modules/schil-en-home/schil/schil.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md), [de assistent](../../../assistent.md)

## Wat de gebruiker kan

Een gebruiker opent met de zoekknop of een sneltoets het zoekvenster en zoekt door het portaal. Wie het recht heeft, stelt in hetzelfde venster een vraag aan Vraag DZT.

## Vervangt uit v1

- SCH-24 - De zoekknop en de sneltoetsen
- SCH-25 - Het zoekvenster: zoeken door het portaal
- SCH-26 - Vraag DZT in het zoekvenster

## Stand in v1

De zoekknop en het zoekvenster staan aan, alleen op het portaal. Vraag DZT staat aan voor wie `vraagdzt` heeft in `/api/ik`.

## Wat anders moet dan in v1

- De afbakening besloot: de schil gaat mee, maar anders. In v2 krijgt elk van de drie portalen een eigen schil op gedeelde bouwstenen.
- knelpunt 1: Eén bestand met veel onderwerpen
- knelpunt 2: Het portaalblok is één functie van 641 regels (telling)

## Hangt af van

Zoeken door alle modules (Milestone 6); de assistent (Milestone 15).

## Open vragen

Geen.
