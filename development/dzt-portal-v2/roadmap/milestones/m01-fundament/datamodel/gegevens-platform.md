# Feature: De gegevens van het platform

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [datamodel](../../../../v1/modules/platform/datamodel/datamodel.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [overgang](../../../overgang.md)

## Wat de gebruiker kan

Het portaal bewaart de stamdata (gebruikers, klanten, projecten en taken), de identiteit met rollen en rechten, de audit, de vlaggen en instellingen, de externe koppelingen, push en de gegevens van de securitybot.

## Vervangt uit v1

- DAT-08 - Stamdata: gebruikers, klanten, projecten en taken
- DAT-09 - Identiteit, rollen en rechten
- DAT-10 - Audit, idempotentie en het logboek van migraties
- DAT-11 - Vlaggen, instellingen en bedrijfsgegevens
- DAT-12 - Externe koppelingen en het Notion-archief
- DAT-13 - Push en meldingen
- DAT-14 - Beveiliging: de securitybot

## Stand in v1

Alle tabellen in deze groep staan aan.

## Wat anders moet dan in v1

- V2 krijgt een eigen datamodel (overgang.md, besluit 1); de tabellen van v1 zijn de bron voor het verhuizen van de gegevens (afbakening).
- De gegevens van v1 in deze groep worden overgezet naar het eigen datamodel van v2; de inhoud en de schermen horen bij de modules die ze gebruiken.
- knelpunt 14: Zes schema's met drie manieren van toegang
- knelpunt 15: Twee audittabellen
- knelpunt 16: Tabellen zonder gevonden gebruik

## Hangt af van

Migraties; de modules identiteit, achtergrond-en-ai, geheimen-en-koppelingen en beveiliging die deze gegevens gebruiken.

## Open vragen

Geen.
