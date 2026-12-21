# Feature: Review door de eigenaar en publiceren op LinkedIn

> **Status:** gepland
> **Milestone:** [m17-marketing-en-eigenaar.md](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [marketing-en-content.md](../../../../v1/modules/marketing/marketing-en-content/marketing-en-content.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening marketing](../../../afbakening/marketing.md); [eisen.md](../../../eisen.md), eis 1 en eis 2

## Wat de gebruiker kan

De eigenaar beoordeelt een post: hij geeft akkoord, vraagt om aanpassing of zet hem op gepubliceerd. De schrijver en de eigenaar krijgen een melding in de inbox bij review en terugkoppeling. Na akkoord kopieert de gebruiker de tekst en opent LinkedIn om de post zelf te plaatsen; het portaal plaatst niets.

## Vervangt uit v1

- MKT-08 - Beoordelen door de eigenaar: akkoord, aanpassen en gepubliceerd
- MKT-09 - Melding in de inbox bij review en terugkoppeling
- MKT-10 - Kopieer en open LinkedIn

## Stand in v1

Gebouwd maar uit achter de flag `marketing`. Meldingen gaan naar de inbox; push is niet gebouwd.

## Wat anders moet dan in v1

- Afbakening: de module gaat mee zoals ze is, in het algemene portaal.
- knelpunt 2: Namen in statussen en teksten.
- knelpunt 4: Gepubliceerd en de cijfers zijn handwerk.
- knelpunt 5: Terug van gepubliceerd naar akkoord laat sporen staan.
- knelpunt 6: Een schrijver kan de tekst wijzigen terwijl de eigenaar hem beoordeelt.
- knelpunt 17: Een melding die niemand ziet.

## Hangt af van

[posts-schrijven.md](posts-schrijven.md); de inbox; het herkennen van de eigenaar.

## Open vragen

Geen
