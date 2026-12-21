# Feature: De oplevering in Mijn DZT en het online akkoord

> **Status:** gepland
> **Milestone:** [Milestone 9: Rond de projecten: documenten, uitvoering en verslagen](../m09-rond-projecten.md)
> **Module in v1:** [Project-uitvoering](../../../../v1/modules/werk/project-uitvoering/project-uitvoering.md)
> **Portaal:** Mijn DZT
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md); [het portaal in drie delen](../../../drie-portalen.md)

## Wat de gebruiker kan

De klant ziet in Mijn DZT de stand van de oplevering, na het tekenen met de restpunten en het rapport. Na afronden zonder handtekening nodigt de eigenaar iemand van de klant uit; die komt met een code per mail binnen, leest het rapport en geeft online akkoord, zonder account.

## Vervangt uit v1

- PUI-23 - De oplevering in Mijn DZT
- PUI-24 - Uitnodigen voor het online akkoord
- PUI-25 - Een code vragen en binnenkomen
- PUI-26 - Het rapport lezen en akkoord geven
- PUI-27 - De mails van het online akkoord

## Stand in v1

Alleen voor projecten met de oplevering aan. De uitnodiging kan alleen de eigenaar; de mails van het akkoord staan in de schaduw (flag `oplevering.akkoord.mail` uit).

## Wat anders moet dan in v1

- De afbakening besloot: Project-uitvoering gaat mee zoals het is, in het algemene portaal.
- De afbakening besloot: het akkoord van de klant op een oplevering hoort in Mijn DZT.
- knelpunt 5: Het akkoord verwijst niet naar zijn document
- knelpunt 9: Staat in het geheugen van het proces
- knelpunt 14: De akkoordmail wacht door te pollen

## Hangt af van

Een project opleveren (deze module) en Mijn DZT (milestone 10).

## Open vragen

Welke rol in v2 mag uitnodigen voor het online akkoord; in v1 alleen de eigenaar.
