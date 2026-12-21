# Feature: Tickets, projecten en inkoop via de koppeling

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Uren-MCP](../../../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md), [eis 7](../../../eisen.md), [de assistent](../../../assistent.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Een teamlid met het recht om werk te gebruiken laat zijn agent een ticket maken, een mail aan de klant over een ticket voorbereiden, projecten en projecttaken lezen, maken en bijwerken, een project wijzigen, een regel in het projectlog zetten en inkooporders maken en lezen. De eigenaar zet een ticket om naar een kans.

## Vervangt uit v1

- MCP-22 - ticket_mail_voorbereiden: alles voor een mail aan de klant over een ticket
- MCP-23 - ticket_maken: een nieuw ticket in Service
- MCP-24 - project_taken: de projecten of de taken van één project
- MCP-25 - taak_aanmaken: één of meer projecttaken maken
- MCP-26 - taak_bijwerken: één projecttaak bijwerken of verplaatsen
- MCP-27 - ticket_naar_sales: een ticket omzetten naar een kans
- MCP-28 - po_maken: een inkooporder op een inkooptaak
- MCP-29 - po_lezen: de inkooporders van een project
- MCP-30 - project_lezen: een project volledig lezen
- MCP-31 - project_bijwerken: velden van een project of een fase wijzigen
- MCP-34 - project_notitie: een regel in het projectlog

## Stand in v1

Achter de schakelaars `uren.mcp` en `mcp.werk`.

## Wat anders moet dan in v1

- De afbakening besloot: de Uren-MCP gaat mee, maar anders. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7); die bewaakt ook de grens tussen admin, team en klant. De koppeling hoort bij de kern, niet bij één van de drie voorkanten.
- knelpunt 9: `taak_bijwerken` zonder `row_version` overschrijft
- knelpunt 15: Keuringen op rollen die de kring al uitsluit

## Hangt af van

Service (Milestone 4); Projecten (Milestone 2); inkooporders en kansen (Milestone 11).

## Open vragen

Geen.
