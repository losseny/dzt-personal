# Feature: Content Hub: verwerking op de achtergrond en opruimen

> **Status:** gepland
> **Milestone:** [m17-marketing-en-eigenaar.md](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [marketing-en-content.md](../../../../v1/modules/marketing/marketing-en-content/marketing-en-content.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening marketing](../../../afbakening/marketing.md); [eisen.md](../../../eisen.md), eis 1 en eis 2

## Wat de gebruiker kan

Een ronde op de achtergrond doet het zware werk van de Content Hub: uitschrijven, vertalen en renderen. Gaat er iets fout, dan start de eigenaar het opnieuw. Hij ruimt het origineel op na het renderen of verwijdert een hele video.

## Vervangt uit v1

- MKT-30 - Het origineel opruimen
- MKT-31 - Opnieuw na een fout
- MKT-32 - Een video verwijderen
- MKT-33 - De ronde content

## Stand in v1

Aan. De ronde draait zonder `UREN_PG` en kijkt niet naar de flag `content`.

## Wat anders moet dan in v1

- Afbakening: de module gaat mee zoals ze is, in het algemene portaal.
- knelpunt 10: De ronde kijkt niet naar de flag.
- knelpunt 11: Geen audit in de Content Hub en de import.
- knelpunt 12: Bestand en rij kunnen uit elkaar lopen.
- knelpunt 13: Een afgebroken upload blijft staan.
- knelpunt 14: Verwijderen zonder versie en met een tijdgrens.

## Hangt af van

[content-video-aanleveren.md](content-video-aanleveren.md); de achtergrondtaken van het portaal; de Whisper-API, Claude en ffmpeg.

## Open vragen

Of een render langer dan 30 minuten kan duren, is in de ontleding onbekend.
