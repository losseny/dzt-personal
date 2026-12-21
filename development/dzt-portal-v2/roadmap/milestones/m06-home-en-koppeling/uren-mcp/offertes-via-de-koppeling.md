# Feature: Offertes via de koppeling

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Uren-MCP](../../../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md), [eis 7](../../../eisen.md), [de assistent](../../../assistent.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Wie offertes mag schrijven laat zijn agent de productdatabase lezen, een conceptofferte opstellen en terugzien en een webversie van de offerte in twee stappen voorbereiden en publiceren.

## Vervangt uit v1

- MCP-46 - offerte_producten: de productdatabase voor offertes
- MCP-47 - offerte_opstellen: een conceptofferte opstellen
- MCP-48 - offerte_lezen: je eigen conceptofferte terugzien
- MCP-49 - offerte_webversie_voorbereiden: stap 1 van de webofferte
- MCP-50 - offerte_webversie_publiceren: stap 2 van de webofferte

## Stand in v1

Achter de schakelaars `uren.mcp` en `mcp.offerte`.

## Wat anders moet dan in v1

- De afbakening besloot: de Uren-MCP gaat mee, maar anders. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7); die bewaakt ook de grens tussen admin, team en klant. De koppeling hoort bij de kern, niet bij één van de drie voorkanten.
- De knelpunten van de module raken deze feature niet.

## Hangt af van

Sales en de offertes (Milestone 11); de webofferte van Mijn DZT (Milestone 10).

## Open vragen

Geen.
