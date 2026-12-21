# Feature: Feedback, nieuws en meldingen via de koppeling

> **Status:** gepland
> **Milestone:** [Milestone 6: Home, zoeken en de koppeling voor agents](../m06-home-en-koppeling.md)
> **Module in v1:** [Uren-MCP](../../../../v1/modules/uren-en-reizen/uren-mcp/uren-mcp.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md), [eis 7](../../../eisen.md), [de assistent](../../../assistent.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Iedereen in de kring laat zijn agent feedback op het portaal geven, de release notes voor het team lezen en zijn eigen meldingen met hun stand zien.

## Vervangt uit v1

- MCP-60 - feedback_geven: feedback op het portaal
- MCP-61 - wat_is_nieuw: de release notes voor het team
- MCP-62 - mijn_meldingen: je eigen meldingen en hun stand

## Stand in v1

`feedback_geven` staat achter `uren.mcp`; de release notes en de meldingen ook achter `mcp.portaal`.

## Wat anders moet dan in v1

- De afbakening besloot: de Uren-MCP gaat mee, maar anders. In v2 wordt dit de koppeling voor agents met rechten per rol (eis 7); die bewaakt ook de grens tussen admin, team en klant. De koppeling hoort bij de kern, niet bij één van de drie voorkanten.
- knelpunt 11: `feedback_geven` schrijft buiten de transactie van de audit

## Hangt af van

Kantoor-hulp voor de feedback (Milestone 15); de release notes van Samenwerking (Milestone 18).

## Open vragen

Geen.
