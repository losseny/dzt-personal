# Feature: De kennisbank via de koppeling

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Uren-MCP](../../../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md), [eis 7](../../../eisen.md), [de assistent](../../../assistent.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Iedereen in de kring laat zijn agent zoeken in de kennisbank, zien welke artikelen aandacht vragen, een artikel maken of bijwerken, een aanvulling verwerken, bijlagen lezen en toevoegen en suggesties uit de kennisbank krijgen bij een ticket of taak.

## Vervangt uit v1

- MCP-38 - kennis_zoeken: zoeken in de kennisbank
- MCP-39 - kennis_onderhoud: welke artikelen aandacht vragen
- MCP-40 - kennis_aanpassen: een aanvulling in een bestaande procedure verwerken
- MCP-41 - kennis_schrijven: een artikel maken of bijwerken
- MCP-42 - kennis_bijlagen: de scripts en bestanden bij een artikel
- MCP-43 - kennis_bijlage_lezen: de tekst van één bijlage
- MCP-44 - kennis_bijlage_toevoegen: een script of bestand bij een artikel zetten
- MCP-45 - Kennissuggesties bij een ticket of taak

## Stand in v1

Achter de schakelaars `uren.mcp` en `mcp.kennis`; de bijlagen ook achter `learning.kennis.bijlagen`.

## Wat anders moet dan in v1

- De afbakening besloot: de Uren-MCP gaat mee, maar anders. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7); die bewaakt ook de grens tussen admin, team en klant. De koppeling hoort bij de kern, niet bij één van de drie voorkanten.
- knelpunt 17: De kennisbank wordt per aanroep helemaal opgehaald

## Hangt af van

De kennisbank van Learning (Milestone 16).

## Open vragen

Geen.
