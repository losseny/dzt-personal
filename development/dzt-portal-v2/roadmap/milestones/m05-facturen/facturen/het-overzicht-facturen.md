# Feature: Het overzicht van facturen

> **Status:** gepland
> **Milestone:** [Milestone 5: Facturen](../m05-facturen.md)
> **Module in v1:** [Facturen](../../../../v1/modules/geld/facturen/facturen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md)

## Wat de gebruiker kan

De eigenaar ziet alle facturen in een overzicht, met waarschuwingen per factuur en de facturen uit Harvest ernaast. Hetzelfde overzicht levert de cijfers voor de ochtendbriefing en het Kantoor.

## Vervangt uit v1

- FAC-07 - De lijst van facturen met waarschuwingen
- FAC-08 - Harvest-facturen naast die van het portaal
- FAC-09 - Het overzicht Facturen
- FAC-28 - Lezers voor de ochtendbriefing en Kantoor

## Stand in v1

Alles staat aan. Het overzicht wordt in Command voor de eigenaar doorgestuurd naar de pagina Sales.

## Wat anders moet dan in v1

- De afbakening besloot: Facturen gaat mee zoals het is, in het algemene portaal. Besloten is ook dat Facturen een kernmodule is (Losseny, 21 december 2026).
- knelpunt 4: Twee vormen van dezelfde Harvest-lijst
- knelpunt 12: Rekenregels in het scherm
- knelpunt 13: De schermen staan in een bestand van een andere module
- knelpunt 14: Het slot per host verschilt
- knelpunt 15: De lijst heeft geen limiet

## Hangt af van

Het Harvest-archief (module harvest-en-overstap, niet in een milestone); de ochtendbriefing en het Kantoor (Milestone 15: De dag, het Kantoor en de assistent).

## Open vragen

Moeten de Harvest-facturen in v2 nog naast die van het portaal staan, nu harvest-en-overstap niet in een milestone zit en alleen de gegevens meeverhuizen?
