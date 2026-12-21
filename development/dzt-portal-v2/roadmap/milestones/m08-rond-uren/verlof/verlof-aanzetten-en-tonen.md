# Feature: Verlof aanzetten en tonen in Mijn week en Wie is waar

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Verlof](../../../../v1/modules/uren-en-reizen/verlof/verlof.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een beheerder zet verlof aan voor de eigenaar of voor het hele team met twee schakelaars op de server; dan verschijnt het menu-item. Goedgekeurd verlof staat in het weekbeeld van Mijn week en de persoon staat als vrij in Wie is waar.

## Vervangt uit v1

- VRL-01 - Verlof aan voor wie: de twee schakelaars en het menu-item
- VRL-14 - Verlof op Mijn week
- VRL-15 - Met verlof in Wie is waar
- VRL-16 - De schakelaars zetten op de server

## Stand in v1

De flag `verlof` staat op true, `verlof.team` op false; het zetten van de schakelaars op de server staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: Verlof gaat mee zoals het is. In v1 is het achter een flag gebouwd op 19 december 2026; of het aan staat is onbekend.
- knelpunt 12: Het scherm staat in het bestand van een andere module
- knelpunt 14: Halve dag op een vaste tijd

## Hangt af van

Eén scherm voor uren (Milestone 3) voor Mijn week; Wie is waar.

## Open vragen

Staat verlof in v1 aan voor het team? De afbakening noemt dat onbekend.
