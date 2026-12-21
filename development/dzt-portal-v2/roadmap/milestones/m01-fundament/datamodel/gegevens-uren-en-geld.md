# Feature: De gegevens van uren en geld

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [datamodel](../../../../v1/modules/platform/datamodel/datamodel.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [overgang](../../../overgang.md)

## Wat de gebruiker kan

Het portaal bewaart de uren, ritten en declaraties, verlof en payroll, facturen, bank en Amex, het financiële dashboard en de inkoop.

## Vervangt uit v1

- DAT-15 - Uren
- DAT-16 - Ritten, reizen en declaraties
- DAT-17 - Verlof, payroll en HR
- DAT-18 - Facturen en de overdracht naar de boekhouding
- DAT-19 - Bank, Amex en geldcategorieën
- DAT-20 - Het schema finance (financieel dashboard)
- DAT-21 - Inkoop, orders en leveranciers

## Stand in v1

Alle tabellen in deze groep staan aan.

## Wat anders moet dan in v1

- V2 krijgt een eigen datamodel (overgang.md, besluit 1); de tabellen van v1 zijn de bron voor het verhuizen van de gegevens (afbakening).
- De gegevens van v1 in deze groep worden overgezet naar het eigen datamodel van v2; de inhoud en de schermen horen bij de modules die ze gebruiken.
- knelpunt 14: Zes schema's met drie manieren van toegang
- knelpunt 16: Tabellen zonder gevonden gebruik

## Hangt af van

Migraties; de gegevens van het platform (stamdata en rechten).

## Open vragen

Geen.
