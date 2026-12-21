# Feature: De huisstijl via de koppeling

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Uren-MCP](../../../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md), [eis 7](../../../eisen.md), [de assistent](../../../assistent.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Iedereen in de kring laat zijn agent de regels van de huisstijl lezen, een document in de huisstijl maken en een mail in de huisstijl opmaken.

## Vervangt uit v1

- MCP-66 - huisstijl_lezen: de regels van de huisstijl
- MCP-67 - document_maken: een document in de huisstijl
- MCP-68 - mail_opmaken: een mail in de huisstijl opmaken

## Stand in v1

Achter de schakelaars `uren.mcp` en `mcp.stijl`.

## Wat anders moet dan in v1

- De afbakening besloot: de Uren-MCP gaat mee, maar anders. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7); die bewaakt ook de grens tussen admin, team en klant. De koppeling hoort bij de kern, niet bij één van de drie voorkanten.
- De knelpunten van de module raken deze feature niet.

## Hangt af van

De huisstijl van het portaal.

## Open vragen

Geen.
