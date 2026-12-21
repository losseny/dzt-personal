# Feature: Uitvoering uit de agenda en projecten die aandacht vragen

> **Status:** gepland
> **Milestone:** [Milestone 2: Klanten en projecten](../m02-klanten-en-projecten.md)
> **Module in v1:** [Projecten](../../../../v1/modules/werk/projecten/projecten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Per lopend project ziet het team een kleur en een zin over de stand, met de vorm van de laatste vijf weken. Uitvoerdatum en uitvoerder komen uit de agenda; het team maakt dat ongedaan, kiest een andere kandidaat of zegt Nee. Een lijst toont de projecten die aandacht vragen. Een beheerder zet de schakelaar en laat een droogloop draaien.

## Vervangt uit v1

- PRJ-38 - De standregel per project (kleur, zin en vorm)
- PRJ-39 - Uitvoerdatum en uitvoerder uit de agenda
- PRJ-40 - Ongedaan, een kandidaat kiezen of Nee op wat uit de agenda komt
- PRJ-41 - Projecten die aandacht vragen
- PRJ-42 - De schakelaar en de droogloop op de opdrachtregel

## Stand in v1

De standregel staat aan. Uitvoerdatum en uitvoerder uit de agenda staan achter de instelling `project_auto` (uit, schaduw of aan); de schakelaar is een opdracht op de server.

## Wat anders moet dan in v1

- De afbakening besloot: Projecten gaat mee zoals het is, in het algemene portaal. Het is een kernmodule; veel andere modules hangen eraan.
- knelpunt 4: Namen en gegevens in de code
- knelpunt 6: Dezelfde regel op meer plekken

## Hangt af van

De projectpagina (deze module) en de agenda (Vandaag en dag, milestone 15).

## Open vragen

Geen.
