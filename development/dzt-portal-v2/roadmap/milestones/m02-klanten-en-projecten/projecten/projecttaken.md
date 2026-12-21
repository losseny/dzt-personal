# Feature: Projecttaken

> **Status:** gepland
> **Milestone:** [Milestone 2: Klanten en projecten](../m02-klanten-en-projecten.md)
> **Module in v1:** [Projecten](../../../../v1/modules/werk/projecten/projecten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het team maakt taken in een project, wijzigt ze, vinkt stappen af, laat een taak wachten op andere taken en haalt een taak weg. Bij een taak staan opmerkingen, foto's, handleidingen en de geschreven uren; een taak is te escaleren en op sleutel te openen. De AI vult een taak aan en het team zegt Ja of Nee op het voorstel. Filters op de projectpagina tonen de taken die ertoe doen.

## Vervangt uit v1

- PRJ-21 - Een taak toevoegen (+ Taak)
- PRJ-22 - Een taak wijzigen
- PRJ-23 - Een stap afvinken via de afvinkroute
- PRJ-24 - Wacht op taken en vanzelf verder
- PRJ-25 - Een taak weghalen
- PRJ-26 - Een taak openen op sleutel
- PRJ-27 - Opmerkingen en foto's bij een taak
- PRJ-28 - Een taak escaleren
- PRJ-29 - Handleidingen bij een taak
- PRJ-30 - Uren op een taak lezen
- PRJ-31 - Vul aan met AI
- PRJ-32 - Ja of Nee op een voorstel van de AI
- PRJ-35 - Filters op de projectpagina

## Stand in v1

Aan achter de vlag `werk`; de handleidingen staan ook achter de vlag `learning`.

## Wat anders moet dan in v1

- De afbakening besloot: Projecten gaat mee zoals het is, in het algemene portaal. Het is een kernmodule; veel andere modules hangen eraan.
- knelpunt 2: Twee wegen om een taak af te vinken
- knelpunt 5: Verschillende tekstgrenzen voor hetzelfde veld
- knelpunt 8: Twee tabellen voor taken

## Hangt af van

De projectpagina (deze module), Uren (milestone 3) voor de uren op een taak en Learning (milestone 16) voor de handleidingen.

## Open vragen

Geen.
