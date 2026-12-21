# Feature: Het bedrijfsoverzicht bekijken

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Bedrijf](../../../../v1/modules/geld/bedrijf/bedrijf.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

De eigenaar opent het overzicht van het bedrijf via het menu, een tegel in de sectie of een kaart. Het toont de vastgelegde bedrijfsgegevens en live de gegevens uit Beheer. Alleen de eigenaar mag het zien, ook op het portaal.

## Vervangt uit v1

- BDR-01 - Het bedrijfsoverzicht ophalen
- BDR-02 - Alleen de eigenaar, ook op het portaal
- BDR-03 - Gegevens uit Beheer live tonen
- BDR-10 - Het scherm Bedrijf in Sales
- BDR-11 - De ingangen: menu, sectietegel en kaart

## Stand in v1

Alles staat aan; het scherm staat in Sales.

## Wat anders moet dan in v1

- De afbakening besloot: Bedrijf gaat mee zoals het is, in het algemene portaal. Het bedrijfsoverzicht is alleen voor de eigenaar.
- Uit de drie portalen: de schermen die alleen van de eigenaar zijn komen in het algemene portaal, afgeschermd met inloggen en rechten; de eigenaar wordt in v2 een rol.
- knelpunt 4: Vaste bronnen en namen in de code
- knelpunt 7: Ingangen naar een pagina met een slot
- knelpunt 8: Twee manieren om de eigenaar te herkennen

## Hangt af van

De bedrijfsgegevens in Beheer (feature De factuur als PDF, het voorbeeld en de pro forma, Milestone 5: Facturen); Home voor de tegel en de kaart (Milestone 6: Home, zoeken en de koppeling voor agents).

## Open vragen

Geen.
