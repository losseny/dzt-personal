# Feature: Een bon inleveren en bijhouden

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Declaraties](../../../../v1/modules/uren-en-reizen/declaraties/declaraties.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker levert per dag een bon in met soort, bedrag, betaalwijze, eventueel een project en een foto of PDF, past hem aan of haalt hem weg zolang de week open is en bekijkt het bonbestand. Hij koppelt een parkeerbon aan een rit en bevestigt een concept dat uit een reis kwam. Een beoordelaar corrigeert een bon na goedkeuring; een bon met Amex wordt bij opslaan aan de afschrijving gekoppeld.

## Vervangt uit v1

- DEC-01 - Bonnen van een periode lezen
- DEC-02 - Een bon inleveren
- DEC-03 - Een bon aanpassen
- DEC-04 - Een bon weghalen
- DEC-05 - Het bonbestand bekijken
- DEC-06 - Een parkeerbon aan een rit koppelen
- DEC-07 - Een bon corrigeren na goedkeuring
- DEC-08 - Een concept uit een reis bevestigen
- DEC-09 - Een bon aan een Amex-afschrijving koppelen bij opslaan

## Stand in v1

Alles staat aan. Concepten uit een reis ontstaan alleen als de reiskostenautomaat aan staat; het koppelen aan Amex heeft geen scherm.

## Wat anders moet dan in v1

- De afbakening besloot: Declaraties gaat mee zoals het is.
- knelpunt 1: De server houdt een datum in de toekomst niet tegen
- knelpunt 4: Elke opslag van een bon koppelt alle open Amex-posten opnieuw
- knelpunt 10: Wie de bonnen van een ander leest, ziet ook de bestanden
- knelpunt 12: De lijsten van soorten staan op vijf plekken
- knelpunt 13: Weghalen kent geen `row_version`
- knelpunt 15: Het bonbestand staat in de rij zelf

## Hangt af van

De weekroute van Uren (Milestone 3); Ritten en reiskosten voor de rit en de reis (deze milestone).

## Open vragen

Geen.
