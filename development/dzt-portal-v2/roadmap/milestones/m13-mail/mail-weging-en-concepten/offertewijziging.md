# Feature: Een offertewijziging uit de mail

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-weging en concepten](../../../../v1/modules/mail-en-communicatie/mail-weging-en-concepten/mail-weging-en-concepten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Het portaal herkent in de mail een gevraagde wijziging van een offerte, stelt twee concepten voor en toetst ze op woorden over de eindklant. Wordt de wijziging uitgevoerd, dan meldt de secretaris dat.

## Vervangt uit v1

- MLW-47 - Een offertewijziging herkennen
- MLW-48 - De twee concepten voorstellen, met de woordtoets op de eindklant
- MLW-49 - De offertewijziging uitvoeren en melden

## Stand in v1

Herkennen staat op het beleid `offertewijziging` (`schaduw`); voorstellen loopt via MLW-49 en de droogloop en schrijft niets; uitvoeren vraagt het beleid `offertewijziging` op `aan` in de uitvoerder.

## Wat anders moet dan in v1

- De afbakening besloot: de module gaat mee, maar anders, in het algemene portaal.
- knelpunt 23: Een vaste voornaam in de prompt van de offertewijziging
- knelpunt 24: Het dagbudget van de offertewijziging telt voor het resultaat
- knelpunt 25: Een kring tussen `acties.mjs` en `offertewijziging.mjs`

## Hangt af van

Mailacties keuren en vastleggen (deze module); Mailacties uitvoeren en ongedaan maken (mail-naar-werk); Offertes (Sales); Kantoor-hulp (de prijsaanvraag) en de Kantoor-motor (de melding).

## Open vragen

Geen.
