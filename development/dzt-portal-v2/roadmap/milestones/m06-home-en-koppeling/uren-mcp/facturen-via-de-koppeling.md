# Feature: Factuurconcepten via de koppeling

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Uren-MCP](../../../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md), [eis 7](../../../eisen.md), [de assistent](../../../assistent.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar laat zijn agent een factuurconcept met vrije regels maken, de link naar de pro forma ophalen en de factuurconcepten lezen.

## Vervangt uit v1

- MCP-63 - factuur_concept_maken: een factuurconcept met vrije regels
- MCP-64 - factuur_proforma: de link naar de pro forma
- MCP-65 - facturen_lezen: de factuurconcepten

## Stand in v1

Achter de schakelaars `uren.mcp` en `mcp.factuur`; alleen voor de eigenaar.

## Wat anders moet dan in v1

- De afbakening besloot: de Uren-MCP gaat mee, maar anders. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7); die bewaakt ook de grens tussen admin, team en klant. De koppeling hoort bij de kern, niet bij één van de drie voorkanten.
- knelpunt 13: De eigenaar wordt op twee plekken bepaald
- knelpunt 14: Vaste daggrenzen naast de tabel

## Hangt af van

Facturen (Milestone 5).

## Open vragen

Geen.
