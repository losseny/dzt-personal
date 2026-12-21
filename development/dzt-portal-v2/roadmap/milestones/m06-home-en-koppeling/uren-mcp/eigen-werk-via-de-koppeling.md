# Feature: Het eigen werk via de koppeling

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Uren-MCP](../../../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md), [eis 7](../../../eisen.md), [de assistent](../../../assistent.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Een medewerker laat zijn agent zijn open taken en tickets, zijn dashboard en zijn takenlijst lezen, tickets zoeken en lezen, een ticket of projecttaak bijwerken, er een interne opmerking bij zetten en een regel van de takenlijst afvinken.

## Vervangt uit v1

- MCP-14 - mijn_werk: je open projecttaken en tickets
- MCP-15 - dashboard_lezen: je werk in één oogopslag
- MCP-16 - takenlijst_lezen: je takenlijst
- MCP-17 - takenlijst_afvinken: een regel van je takenlijst op klaar zetten
- MCP-18 - werk_zoeken: tickets zoeken
- MCP-19 - werk_lezen: één ticket of projecttaak lezen
- MCP-20 - werk_bijwerken: een ticket of projecttaak bijwerken
- MCP-21 - werk_opmerking: een interne opmerking bij een ticket of projecttaak

## Stand in v1

Achter de schakelaars `uren.mcp` en `mcp.werk`. `dashboard_lezen` verwijst in v1 naar een naam buiten zijn bereik.

## Wat anders moet dan in v1

- De afbakening besloot: de Uren-MCP gaat mee, maar anders. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7); die bewaakt ook de grens tussen admin, team en klant. De koppeling hoort bij de kern, niet bij één van de drie voorkanten.
- knelpunt 1: `dashboard_lezen` verwijst naar een naam buiten zijn bereik
- knelpunt 2: `dashboard_lezen` slaat de keuring van de groep over

## Hangt af van

Service (Milestone 4); de takenlijst en het dashboard van Vandaag en dag (Milestone 15).

## Open vragen

Geen.
