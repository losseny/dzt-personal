# Feature: Release notes en wat is er nieuw

> **Status:** gepland
> **Milestone:** [m18-ontwikkelportaal](../m18-ontwikkelportaal.md)
> **Module in v1:** [samenwerking](../../../../v1/modules/platform/samenwerking/samenwerking.md)
> **Portaal:** ontwikkeling
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Een ontwikkelaar schrijft een release note, ook bij een opgeloste feedbackmelding. Een teamlid ziet bij het openen van een app wat er nieuw is en ziet onder de inbox de versie met alle release notes.

## Vervangt uit v1

- SAM-12 - Een release note schrijven
- SAM-13 - Release notes op de opdrachtregel tonen
- SAM-14 - De versie en de release notes lezen
- SAM-15 - Wat is er nieuw: het venster bij het openen van een app en Gezien
- SAM-16 - De versie onder de inbox met alle release notes
- SAM-17 - Een release note bij een opgeloste feedbackmelding

## Stand in v1

Staat aan; schrijven en tonen op de opdrachtregel gaan via een script.

## Wat anders moet dan in v1

- Besloten: de release notes gaan mee in het ontwikkelportaal (afbakening).
- knelpunt 8: `release.feedback` verwijst niet naar `feedback`
- knelpunt 9: De versie die draait is de laatste release note, niet de commit
- knelpunt 10: Gezien controleert niet wat de gebruiker mag zien
- knelpunt 11: Gezien is het hoogste getoonde id
- knelpunt 12: De klantcontrole hangt af van de stamdata
- knelpunt 13: Een geweigerde note bij opgeloste feedback valt stil
- knelpunt 14: Het toetsblok voor de terugmigratie van 1199 draait niet meer

## Hangt af van

De feedback (kantoor-hulp); de inbox (zoeken-en-inbox); rollen en rechten.

## Open vragen

Geen.
