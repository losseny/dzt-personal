# Feature: Projectdocumenten en documentatie via de koppeling

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Uren-MCP](../../../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md), [eis 7](../../../eisen.md), [de assistent](../../../assistent.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Een teamlid laat zijn agent de documentatie van een project lezen, plekken en apparaten in één keer zetten, een Drive-document aan een project hangen, de documenten van een project lezen en status, versie of titel van een document bijwerken.

## Vervangt uit v1

- MCP-32 - documentatie_lezen: de documentatie van een project in lagen
- MCP-33 - documentatie_bijwerken: plekken en apparaten in één keer zetten
- MCP-35 - document_koppelen: een Drive-document aan een project hangen
- MCP-36 - project_documenten: de documenten van een project
- MCP-37 - document_bijwerken: status, versie of titel van een document

## Stand in v1

Achter de schakelaars `uren.mcp` en `mcp.werk`.

## Wat anders moet dan in v1

- De afbakening besloot: de Uren-MCP gaat mee, maar anders. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7); die bewaakt ook de grens tussen admin, team en klant. De koppeling hoort bij de kern, niet bij één van de drie voorkanten.
- De knelpunten van de module raken deze feature niet.

## Hangt af van

Projecten, de projectdocumenten en de documentatie (Milestones 2 en 9).

## Open vragen

Geen.
