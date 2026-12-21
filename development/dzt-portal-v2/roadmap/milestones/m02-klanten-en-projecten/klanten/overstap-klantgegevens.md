# Feature: De klantgegevens uit Notion naar de eigen database

> **Status:** gepland
> **Milestone:** [m02-klanten-en-projecten](../m02-klanten-en-projecten.md)
> **Module in v1:** [klanten](../../../../v1/modules/klanten/klanten/klanten.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

De klantgegevens komen uit de eigen database in plaats van uit Notion. Een beheerder kan een klant van v1 nog aan een Notion-klant koppelen; scripts importeren het Notion-archief en verhuizen de gegevens naar één klantrecord.

## Vervangt uit v1

- KLA-09 - Koppelvoorstellen naar een Notion-klant
- KLA-10 - Klantgegevens lezen uit Notion of PostgreSQL
- KLA-35 - Import uit het Notion-archief
- KLA-36 - Verhuizen naar één klantrecord

## Stand in v1

Koppelvoorstellen en het lezen staan aan; de bron hangt af van `crm.postgres` en `crm.klanttabel` (beide false). Import en verhuizing zijn scripts.

## Wat anders moet dan in v1

- Gaat mee zoals het is; klanten is een kernmodule die bijna elke module leest (afbakening).
- `knelpunt 3: Drie plekken voor hetzelfde profiel`
- `knelpunt 4: De velden in de vorm van Notion`
- `knelpunt 5: Staat in het geheugen van het proces`
- `knelpunt 6: Herkennen op naam en tekst`
- `knelpunt 7: Namen en gegevens in de code`

## Hangt af van

Geheimen en koppelingen (de koppeling met Notion); de overname van v1 (m07) voor de gegevens zelf.

## Open vragen

Welke stand van `crm.postgres` en `crm.klanttabel` in productie geldt, is volgens de ontleding onbekend.
