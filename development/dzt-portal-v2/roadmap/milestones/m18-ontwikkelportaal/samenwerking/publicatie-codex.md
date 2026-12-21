# Feature: Een publicatie van Codex aanvragen en goedkeuren

> **Status:** gepland
> **Milestone:** [m18-ontwikkelportaal](../m18-ontwikkelportaal.md)
> **Module in v1:** [samenwerking](../../../../v1/modules/platform/samenwerking/samenwerking.md)
> **Portaal:** ontwikkeling
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Codex vraagt een publicatie aan en Claude reviewt die. De eigenaar ziet de aanvragen in het portaal en keurt ze goed of af. Een goedgekeurde aanvraag kan worden gepubliceerd en weer teruggedraaid, onder een schakelaar.

## Vervangt uit v1

- SAM-05 - Een publicatie aanvragen (Codex)
- SAM-06 - Een aanvraag reviewen (Claude)
- SAM-07 - Aanvragen van Codex zien in het portaal
- SAM-08 - Een aanvraag goedkeuren of afwijzen
- SAM-09 - Een goedgekeurde aanvraag publiceren (Codex)
- SAM-10 - Een publicatie terugdraaien
- SAM-11 - De schakelaar `codex.publicatie` en de stand

## Stand in v1

Aanvragen, reviewen, terugdraaien en de schakelaar werken op de opdrachtregel. Goedkeuren staat aan maar heeft geen gevolg: publiceren staat achter de flag codex.publicatie (uit).

## Wat anders moet dan in v1

- Open in de afbakening: of Codex in v2 nog meewerkt.
- knelpunt 1: Het goedkeurscherm staat in een bestand dat Codex zelf mag publiceren
- knelpunt 2: Codex draait onder hetzelfde Windows-account als productie
- knelpunt 3: De goedkeuring en de audit lopen buiten de transactie van de mutatie
- knelpunt 4: Het Ja wordt bewaard terwijl de vlag uit staat
- knelpunt 5: De stappen van het script hebben geen audit
- knelpunt 6: Terugdraaien zonder controle achteraf
- knelpunt 7: Migratie 1506 heeft geen terugmigratie
- knelpunt 15: Het script heeft geen toets

## Hangt af van

Uitrollen en terugrollen (uitrol-en-bewaking); de toetsketen (toetsen-en-poorten); rollen en rechten.

## Open vragen

Werkt Codex in v2 nog mee (afbakening)?
