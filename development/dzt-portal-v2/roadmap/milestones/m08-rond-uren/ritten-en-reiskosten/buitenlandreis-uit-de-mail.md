# Feature: Een buitenlandreis uit de mail

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Ritten en reiskosten](../../../../v1/modules/uren-en-reizen/ritten-en-reiskosten/ritten-en-reiskosten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Het portaal herkent boekingen voor een buitenlandreis in de mail, voegt ze samen tot een reis en zet na de reis concepten voor bonnen, een todo en een werkblok klaar voor de reiziger.

## Vervangt uit v1

- RIT-25 - Een buitenlandreis herkennen uit de mail
- RIT-26 - Boekingen samenvoegen tot een reis
- RIT-27 - Na de reis: concepten, todo en werkblok klaarzetten

## Stand in v1

Alles draait in de schaduw onder het beleid `reiskosten.buitenland`; het klaarzetten na de reis gebeurt alleen bij de stand `aan`.

## Wat anders moet dan in v1

- De afbakening besloot: Ritten en reiskosten gaat mee zoals het is; de module hangt aan Uren (het reisuur bij een klantuur).
- knelpunt 10: Herkenning op vaste tekst in mail
- knelpunt 11: Elke ronde leest de mail van 120 dagen opnieuw
- knelpunt 12: De boeking hoort bij de eerste redacteur van de mailbox
- knelpunt 20: Een reis kan blijven hangen

## Hangt af van

Mail (Milestone 13) voor het lezen van de boekingen; Een bon inleveren en bijhouden van Declaraties voor de concepten.

## Open vragen

Geen.
