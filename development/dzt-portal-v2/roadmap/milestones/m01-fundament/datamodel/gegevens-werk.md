# Feature: De gegevens van tickets en projecten

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [datamodel](../../../../v1/modules/platform/datamodel/datamodel.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [overgang](../../../overgang.md)

## Wat de gebruiker kan

Het portaal bewaart tickets en support, projecten met fases, taken en log, de projectdocumentatie en de oplevering met licenties en documenten.

## Vervangt uit v1

- DAT-30 - Tickets en support
- DAT-31 - Projecten: fases, taken en log
- DAT-32 - Projectdocumentatie
- DAT-33 - Oplevering, licenties en documenten

## Stand in v1

Alle tabellen in deze groep staan aan.

## Wat anders moet dan in v1

- V2 krijgt een eigen datamodel (overgang.md, besluit 1); de tabellen van v1 zijn de bron voor het verhuizen van de gegevens (afbakening).
- De gegevens van v1 in deze groep worden overgezet naar het eigen datamodel van v2; de inhoud en de schermen horen bij de modules die ze gebruiken.
- knelpunt 16: Tabellen zonder gevonden gebruik

## Hangt af van

Migraties; de gegevens van het platform (stamdata en rechten).

## Open vragen

Geen.
