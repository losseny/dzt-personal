# Feature: Uren schrijven via de koppeling

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Uren-MCP](../../../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md), [eis 7](../../../eisen.md), [de assistent](../../../assistent.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Een medewerker laat zijn agent zijn projecten en taken lezen, zijn week lezen, uren in zijn eigen week zetten, een via de agent gezet uur wijzigen en de reis bij een klantuur schrijven. Altijd voor het eigen account.

## Vervangt uit v1

- MCP-09 - mijn_projecten: de projecten en taken waarop je uren schrijft
- MCP-10 - mijn_week_lezen: je uren van één week
- MCP-11 - uren_schrijven: uren in je eigen week zetten
- MCP-12 - uur_wijzigen: een uur wijzigen dat via Claude is gezet
- MCP-13 - reis_schrijven: de reis bij een klantuur

## Stand in v1

Achter de schakelaar `uren.mcp`.

## Wat anders moet dan in v1

- De afbakening besloot: de Uren-MCP gaat mee, maar anders. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7); die bewaakt ook de grens tussen admin, team en klant. De koppeling hoort bij de kern, niet bij één van de drie voorkanten.
- knelpunt 3: Twee daglimieten die elkaar niet zien
- knelpunt 10: Twee gelijke uren op één dag kunnen niet via Claude
- knelpunt 20: Uren-tools staan altijd in de lijst

## Hangt af van

Uren (Milestone 3); De reis bij een klantuur (Milestone 3).

## Open vragen

Geen.
