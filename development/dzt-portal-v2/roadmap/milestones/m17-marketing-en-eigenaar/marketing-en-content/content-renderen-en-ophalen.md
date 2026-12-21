# Feature: Content Hub: renderen en ophalen

> **Status:** gepland
> **Milestone:** [m17-marketing-en-eigenaar.md](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [marketing-en-content.md](../../../../v1/modules/marketing/marketing-en-content/marketing-en-content.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening marketing](../../../afbakening/marketing.md); [eisen.md](../../../eisen.md), eis 1 en eis 2

## Wat de gebruiker kan

De eigenaar laat een bewerkte video renderen in drie formaten, in het Nederlands of het Engels, met ondertitels en logo. Daarna speelt hij het origineel en de renders af en downloadt hij ze.

## Vervangt uit v1

- MKT-28 - Renderen in formaten en talen
- MKT-29 - Video en renders afspelen en downloaden

## Stand in v1

Aan achter de flag `content`; renderen vraagt ffmpeg op de server.

## Wat anders moet dan in v1

- Afbakening: de module gaat mee zoals ze is, in het algemene portaal.
- knelpunt 3: Vaste waarden in de code.
- knelpunt 14: Verwijderen zonder versie en met een tijdgrens.

## Hangt af van

[content-uitschrijven-en-knippen.md](content-uitschrijven-en-knippen.md); [content-verwerking-en-beheer.md](content-verwerking-en-beheer.md); ffmpeg; het logo en de lettertypen uit de Offertekit.

## Open vragen

Geen
