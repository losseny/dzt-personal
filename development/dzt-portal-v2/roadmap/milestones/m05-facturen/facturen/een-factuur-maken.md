# Feature: Een factuur maken uit uren, een offerte of een PO

> **Status:** gepland
> **Milestone:** [Milestone 5: Facturen](../m05-facturen.md)
> **Module in v1:** [Facturen](../../../../v1/modules/geld/facturen/facturen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md)

## Wat de gebruiker kan

De eigenaar ziet per project wat er te factureren is en welke uren nog open staan. Hij maakt een concept uit goedgekeurde uren, een vrije factuur met een vaste prijs of een termijn, termijnfacturen uit een offerte met akkoord of een factuur uit het voorstel bij een PO, dat hij met Ja of Nee afhandelt. In v1 houdt alleen het account van de eigenaar de factuurrechten.

## Vervangt uit v1

- FAC-01 - Te factureren per project
- FAC-02 - Open uren van een project
- FAC-03 - Concept uit goedgekeurde uren van een project
- FAC-04 - Vrije factuur (vaste prijs of termijn)
- FAC-05 - Termijnfacturen uit een offerte met akkoord
- FAC-06 - Factuurvoorstel uit een PO: lezen, Ja en Nee

## Stand in v1

Alles staat aan. De open uren van een project (FAC-02) hebben een route maar geen gevonden scherm.

## Wat anders moet dan in v1

- De afbakening besloot: Facturen gaat mee zoals het is, in het algemene portaal. Besloten is ook dat Facturen een kernmodule is (Losseny, 21 december 2026).
- knelpunt 9: Namen en waarden in de code

## Hangt af van

Goedgekeurde uren (Milestone 3: Uren); ritten en bonnen (Milestone 8: Rond de uren); offertes en het factuurvoorstel uit een PO (Milestone 11: Sales). Zie `koppelingen.md` van de module.

## Open vragen

Geen.
