# Feature: Inkoopfacturen uit de mail binnenhalen

> **Status:** gepland
> **Milestone:** [Milestone 12: Geld](../m12-geld.md)
> **Module in v1:** [Inkoop](../../../../v1/modules/geld/inkoop/inkoop.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Inkoopfacturen die in de mail van de eigenaar binnenkomen, komen vanzelf in de lijst: uit het Gmail-label en uit de weging van de mail. Is het label weg, dan gaat de factuur op betaald. De eigenaar ververst de lijst op een klik; met een commando op de pc vult hij de lijst aan uit oude mail en zet hij het Exact-adres.

## Vervangt uit v1

- INK-01 - Een factuurmail vastleggen uit de weging
- INK-02 - Nieuwe facturen uit het Gmail-label
- INK-03 - Betaald als het label weg is
- INK-04 - Nu verversen
- INK-21 - Terugvullen uit oude mail en het Exact-adres zetten op de pc

## Stand in v1

Het vastleggen uit de weging draait alleen in de schaduw; de labelronde hangt aan de sleutel `inkoopfactuur` (begin schaduw); Nu verversen werkt alleen met die sleutel niet op uit; de commando's staan aan.

## Wat anders moet dan in v1

- De afbakening besloot: Inkoop gaat mee zoals het is, in het algemene portaal.
- knelpunt 1: Twee bronnen voor dezelfde factuur
- knelpunt 3: Twee Gmail-koppelingen
- knelpunt 4: Label weg is betaald
- knelpunt 11: Namen en waarden in de code
- knelpunt 16: De labelronde wacht drie dagen

## Hangt af van

De mail (Milestone 13: Mail): de Gmail-koppelingen, de weging en de beleidssleutels; de achtergrondtaken (Milestone 1: Het fundament).

## Open vragen

Geen.
