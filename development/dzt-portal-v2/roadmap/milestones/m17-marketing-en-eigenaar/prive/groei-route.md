# Feature: Groei: de route met coach en gewoontetracker

> **Status:** gepland
> **Milestone:** [Milestone 17: Marketing en de onderdelen van de eigenaar](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [Privé](../../../../v1/modules/prive/prive/prive.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Alleen de eigenaar](../../../afbakening/prive.md); [drie portalen](../../../drie-portalen.md), besluit van 21 december 2026 over de schermen van de eigenaar; [eisen](../../../eisen.md), eis 7 (koppeling voor agents met rechten per rol)

## Wat de gebruiker kan

De eigenaar bekijkt en start de groeiroute, gebruikt het kompas, beheert fasen en stappen, vinkt punten af en houdt gewoonten bij. Een coach van de dag helpt bij het formuleren. In het eigen gesprek met Claude leest en werkt de eigenaar Groei en leren bij. Alleen de eigenaar.

## Vervangt uit v1

- PRV-13 - Groei: de route bekijken en starten
- PRV-14 - Groei: het kompas
- PRV-15 - Groei: fasen beheren
- PRV-16 - Groei: stappen lezen en beheren
- PRV-17 - Groei: een punt van de afvinklijst vinken
- PRV-18 - Groei: de gewoontetracker
- PRV-19 - Groei: de coach van de dag en Formuleer met de coach
- PRV-20 - Groei en leren in het eigen gesprek (MCP)

## Stand in v1

Alles staat achter de flag `cc.groei` (uit); leren in het gesprek ook achter `groei.leren` (uit). De tools in het gesprek bestaan alleen in de lokale koppeling, nooit op afstand.

## Wat anders moet dan in v1

- De afbakening besloot: Privé gaat mee zoals het is, in het algemene portaal; alle vijf onderdelen (Groei, Fit, Verbouwing, Financiën en Strategie) gaan mee, afgeschermd met rollen en rechten.
- knelpunt 9: Verschillende sloten per onderdeel.

## Hangt af van

Toegang tot de onderdelen van de eigenaar (deze milestone); Assistent en gesprek (de tools in het gesprek); Kantoor-motor (de kaart met board-tips).

## Open vragen

Geen.
