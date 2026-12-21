# Feature: Het projectenbord

> **Status:** gepland
> **Milestone:** [Milestone 2: Klanten en projecten](../m02-klanten-en-projecten.md)
> **Module in v1:** [Projecten](../../../../v1/modules/werk/projecten/projecten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het team ziet alle projecten als kaarten in kolommen, met de taken op deadline onder Nu bezig. Een projectkaart sleept naar een andere kolom en dat is ongedaan te maken; een project komt op het bord of wordt nieuw gemaakt. Andere schermen, zoals de klantkaart en het overzicht, lezen de stand van de projecten.

## Vervangt uit v1

- PRJ-01 - Het projectenbord lezen
- PRJ-02 - Taken op deadline (Nu bezig)
- PRJ-03 - Een projectkaart naar een andere kolom slepen
- PRJ-04 - Slepen ongedaan maken
- PRJ-05 - Een project op het bord zetten of nieuw maken
- PRJ-55 - De stand van projecten voor de klantkaart en het overzicht

## Stand in v1

Aan achter de vlag `werk`. De stand voor de klantkaart heeft zelf geen vlag; het overzicht geeft lege lijsten met `werk` uit.

## Wat anders moet dan in v1

- De afbakening besloot: Projecten gaat mee zoals het is, in het algemene portaal. Het is een kernmodule; veel andere modules hangen eraan.
- knelpunt 6: Dezelfde regel op meer plekken
- knelpunt 9: Ongedaan na slepen leunt op de audit

## Hangt af van

Klanten (deze milestone) en het fundament met rechten per rol (milestone 1).

## Open vragen

Geen.
