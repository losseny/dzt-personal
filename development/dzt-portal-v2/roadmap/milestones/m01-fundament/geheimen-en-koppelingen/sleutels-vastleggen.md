# Feature: Sleutels en toestemmingen vastleggen

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [geheimen-en-koppelingen](../../../../v1/modules/platform/geheimen-en-koppelingen/geheimen-en-koppelingen.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Een beheerder legt op de server de sleutels en toestemmingen vast die het portaal nodig heeft: de toestemmingen voor Drive, de wachtwoordzin van de back-up en de sleutels van Harvest, Notion, OpenAI, Google Routes en de koppeling op afstand voor Claude.

## Vervangt uit v1

- GEH-19 - De toestemming voor Drive vastleggen (back-up)
- GEH-20 - De toestemming voor Drive lezen vastleggen
- GEH-21 - De toestemming voor Drive vastleggen (AMEX-overzicht)
- GEH-22 - De toestemming voor Drive vastleggen (documentatiemap)
- GEH-23 - De wachtwoordzin van de back-up vastleggen
- GEH-24 - De sleutel van Harvest vastleggen
- GEH-25 - De leessleutel van Notion vastleggen
- GEH-26 - De schrijfsleutel van Notion voor notities vastleggen
- GEH-27 - De sleutel van OpenAI vastleggen
- GEH-28 - De sleutel van Google Routes vastleggen
- GEH-29 - Het geheim van de koppeling op afstand voor Claude maken

## Stand in v1

Staat aan; elk geheim heeft een eigen script op de server.

## Wat anders moet dan in v1

- Gaat mee, maar anders: de geheimenstore van v1 hangt aan Windows (afbakening).
- knelpunt 13: Het Client-secret staat in elk Google-geheim
- knelpunt 14: Namen en adressen in de code
- knelpunt 15: Dezelfde functie in zeven scripts
- knelpunt 16: De wachtwoordzin wordt anders gekeurd dan bewaard
- knelpunt 18: Eén script vangt een netwerkfout niet af
- knelpunt 20: Een nieuw geheim voor de MCP op afstand werkt pas na herstarten

## Hangt af van

Geheimen veilig bewaren; aanmelden bij Google (feature Bestanden in Google Drive).

## Open vragen

Geen.
