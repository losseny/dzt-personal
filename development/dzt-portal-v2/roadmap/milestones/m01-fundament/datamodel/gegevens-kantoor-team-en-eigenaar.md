# Feature: De gegevens van kantoor, team en de eigenaar

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [datamodel](../../../../v1/modules/platform/datamodel/datamodel.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [overgang](../../../overgang.md)

## Wat de gebruiker kan

Het portaal bewaart de gegevens van het Kantoor en de assistent, het team met profiel, feedback en releases, notities en de kennisbank, locatie en aanwezigheid, Learning en de afgeschermde onderdelen van de eigenaar. Bij de onderdelen van de eigenaar mag alleen de eigenaar.

## Vervangt uit v1

- DAT-39 - Kantoor en assistent
- DAT-40 - Team: profiel, feedback, releases en AI-werknemers
- DAT-41 - Notities, kennisbank en verslagen
- DAT-42 - Locatie en aanwezigheid
- DAT-43 - Het schema learning en het seizoen
- DAT-44 - De privé-schema's van de eigenaar
- DAT-45 - Strategie

## Stand in v1

Alle tabellen in deze groep staan aan; de privé-schema's en strategie zijn alleen voor de eigenaar.

## Wat anders moet dan in v1

- V2 krijgt een eigen datamodel (overgang.md, besluit 1); de tabellen van v1 zijn de bron voor het verhuizen van de gegevens (afbakening).
- De gegevens van v1 in deze groep worden overgezet naar het eigen datamodel van v2; de inhoud en de schermen horen bij de modules die ze gebruiken.
- knelpunt 14: Zes schema's met drie manieren van toegang
- knelpunt 16: Tabellen zonder gevonden gebruik

## Hangt af van

Migraties; de gegevens van het platform (stamdata en rechten); rollen en rechten (identiteit) voor de afscherming.

## Open vragen

Geen.
