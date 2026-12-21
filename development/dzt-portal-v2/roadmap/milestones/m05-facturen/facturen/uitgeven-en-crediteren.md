# Feature: Een factuur uitgeven en crediteren

> **Status:** gepland
> **Milestone:** [Milestone 5: Facturen](../m05-facturen.md)
> **Module in v1:** [Facturen](../../../../v1/modules/geld/facturen/facturen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md)

## Wat de gebruiker kan

De eigenaar geeft een concept uit met het volgende doorlopende nummer en maakt een creditnota op een uitgegeven factuur. Alle bedragen worden gerekend in hele centen.

## Vervangt uit v1

- FAC-14 - Een factuur uitgeven
- FAC-18 - Creditnota
- FAC-29 - Geld als eenheid: hele centen

## Stand in v1

Alles staat aan. De back-up na uitgifte draait alleen zonder `UREN_PG`.

## Wat anders moet dan in v1

- De afbakening besloot: Facturen gaat mee zoals het is, in het algemene portaal. Besloten is ook dat Facturen een kernmodule is (Losseny, 21 december 2026). In v1 vervangt deze module Harvest vanaf 1 januari 2027.
- knelpunt 1: De creditnota koppelt via `volgorde`
- knelpunt 10: De nummerreeks hangt aan het Harvest-archief

## Hangt af van

De factuur-PDF (feature De factuur als PDF, het voorbeeld en de pro forma); de back-up (Milestone 1: Het fundament).

## Open vragen

Waar begint de nummerreeks in v2, nu die in v1 aan het Harvest-archief hangt?
