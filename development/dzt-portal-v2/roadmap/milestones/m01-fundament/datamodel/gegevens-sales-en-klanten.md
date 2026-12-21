# Feature: De gegevens van sales en klanten

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [datamodel](../../../../v1/modules/platform/datamodel/datamodel.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [overgang](../../../overgang.md)

## Wat de gebruiker kan

Het portaal bewaart kansen, leads, offertes met hun versies en webpagina, producten en prijzen, marketing, de gegevens van klanten met contracten en storingen en de login van klanten voor het klantportaal.

## Vervangt uit v1

- DAT-22 - Sales: kansen, opvolgen, leads en aanvragen
- DAT-23 - Offertes en offerteversies
- DAT-24 - De offerte als webpagina en de persoonlijke link
- DAT-25 - Producten, prijzen en scope
- DAT-26 - Marketing en content
- DAT-27 - Klanten: documenten, contacten en dossier
- DAT-28 - Care-contracten, klantreis en storingen
- DAT-29 - Klantportaal en de login van klanten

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
