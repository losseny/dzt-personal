# Feature: De kopie van notities in Notion

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Notities](../../../../v1/modules/command-kantoor-en-assistent/notities/notities.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Een beheerder beheert de kopie van notities in Notion; per klant bestaat er een dossierpagina in Notion.

## Vervangt uit v1

- NOT-27 - De dossierpagina per klant in Notion
- NOT-28 - De Notion-kopie van notities
- NOT-29 - De Notion-kopie beheren

## Stand in v1

Het beheer staat aan als scherm en route; de dossierpagina en de kopie zelf worden niet aangeroepen.

## Wat anders moet dan in v1

- De afbakening besloot: Notities gaat mee zoals het is. De notities uit Notion vervallen als Notion wordt opgezegd.
- knelpunt 1: Code en scherm voor onderdelen die niet meer draaien
- knelpunt 13: Twee integratienamen voor Notion

## Hangt af van

De koppeling met Notion (geheimen-en-koppelingen).

## Open vragen

Vervalt dit onderdeel helemaal zodra Notion wordt opgezegd, of moet v2 het tot dan kunnen? Nog niet besloten.
