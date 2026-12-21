# Feature: Strategie: vragen, paneladvies en besluiten

> **Status:** gepland
> **Milestone:** [Milestone 17: Marketing en de onderdelen van de eigenaar](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [Privé](../../../../v1/modules/prive/prive/prive.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Alleen de eigenaar](../../../afbakening/prive.md); [drie portalen](../../../drie-portalen.md), besluit van 21 december 2026 over de schermen van de eigenaar; [eisen](../../../eisen.md), eis 7 (koppeling voor agents met rechten per rol)

## Wat de gebruiker kan

De eigenaar leest en zoekt strategische vragen, besluiten en documenten, legt een vraag vast en zet een besluit, ook in het eigen gesprek met Claude. De vragen, adviseurs en documenten uit het Notion-archief zijn over te nemen. Alleen de eigenaar.

## Vervangt uit v1

- PRV-39 - Strategie: vragen, besluiten en documenten lezen en zoeken
- PRV-40 - Strategie: een vraag vastleggen
- PRV-41 - Strategie: een besluit zetten of een vraag aanpassen
- PRV-42 - Strategie in het eigen gesprek (MCP)
- PRV-43 - Strategie: import uit het Notion-archief

## Stand in v1

Alles staat aan zonder flag; vastleggen en een besluit zetten hebben geen knop op het scherm. De import loopt met een script.

## Wat anders moet dan in v1

- De afbakening besloot: Privé gaat mee zoals het is, in het algemene portaal; alle vijf onderdelen (Groei, Fit, Verbouwing, Financiën en Strategie) gaan mee, afgeschermd met rollen en rechten.
- In de afbakening is Strategie van het bedrijf, de andere vier onderdelen zijn privé van de eigenaar.
- knelpunt 9: Verschillende sloten per onderdeel.
- knelpunt 11: Strategie is alleen via Claude te vullen.

## Hangt af van

Toegang tot de onderdelen van de eigenaar (deze milestone); Assistent en gesprek (de tools in het gesprek); Sales (de koppeling met een deal); Notion-archief (de import).

## Open vragen

Of Strategie, dat van het bedrijf is, alleen voor de eigenaar blijft of ook voor andere rollen open gaat.
