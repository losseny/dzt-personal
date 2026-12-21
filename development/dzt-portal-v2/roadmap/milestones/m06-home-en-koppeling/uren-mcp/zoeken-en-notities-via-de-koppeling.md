# Feature: Zoeken en notities via de koppeling

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Uren-MCP](../../../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md), [eis 7](../../../eisen.md), [de assistent](../../../assistent.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Iedereen in de kring laat zijn agent zoeken in heel DZT. Wie notities mag schrijven laat zijn agent zijn notities zoeken en lezen, een nieuwe notitie schrijven en tekst onderaan een notitie zetten.

## Vervangt uit v1

- MCP-55 - dzt_zoeken: zoeken in heel DZT
- MCP-56 - notities_zoeken: zoeken in je notities
- MCP-57 - notitie_lezen: één notitie helemaal
- MCP-58 - notitie_schrijven: een nieuwe notitie
- MCP-59 - notitie_aanvullen: tekst onderaan een notitie

## Stand in v1

Achter de schakelaars `uren.mcp` en `mcp.zoeken` of `mcp.notities`.

## Wat anders moet dan in v1

- De afbakening besloot: de Uren-MCP gaat mee, maar anders. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7); die bewaakt ook de grens tussen admin, team en klant. De koppeling hoort bij de kern, niet bij één van de drie voorkanten.
- De knelpunten van de module raken deze feature niet.

## Hangt af van

Zoeken (deze milestone); Notities (Milestone 15).

## Open vragen

Geen.
