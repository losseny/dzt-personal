# Feature: Klanten via de koppeling

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Uren-MCP](../../../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md), [eis 7](../../../eisen.md), [de assistent](../../../assistent.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Een teamlid laat zijn agent de klanten lezen zoals het portaal ze toont, de feiten van een klant als korte kaart, de klantkaart en, met het recht voor stamdata, een nieuwe klant aanmaken.

## Vervangt uit v1

- MCP-51 - klanten_lijst: de klanten zoals het portaal ze toont
- MCP-52 - klant_feiten: de feiten van een klant als korte kaart
- MCP-53 - klant_kaart: de klantkaart van het portaal
- MCP-54 - klant_aanmaken: een nieuwe klant

## Stand in v1

Achter de schakelaars `uren.mcp` en `mcp.klanten`.

## Wat anders moet dan in v1

- De afbakening besloot: de Uren-MCP gaat mee, maar anders. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7); die bewaakt ook de grens tussen admin, team en klant. De koppeling hoort bij de kern, niet bij één van de drie voorkanten.
- knelpunt 14: Vaste daggrenzen naast de tabel

## Hangt af van

Klanten (Milestone 2).

## Open vragen

Geen.
