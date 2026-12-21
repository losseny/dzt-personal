# Feature: Fit: trainingsplan, check-in en coach

> **Status:** gepland
> **Milestone:** [Milestone 17: Marketing en de onderdelen van de eigenaar](../m17-marketing-en-eigenaar.md)
> **Module in v1:** [Privé](../../../../v1/modules/prive/prive/prive.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Alleen de eigenaar](../../../afbakening/prive.md); [drie portalen](../../../drie-portalen.md), besluit van 21 december 2026 over de schermen van de eigenaar

## Wat de gebruiker kan

De eigenaar bekijkt het trainingsplan en de stand van de week, vinkt trainingen af, doet de dagelijkse check-in en exporteert de gegevens. Een coach stuurt in de ochtend en de avond een push en de gekoppelde trainingen in de agenda worden waargenomen. Alleen de eigenaar.

## Vervangt uit v1

- PRV-03 - Fit: plan en weekstand bekijken
- PRV-04 - Fit: een training afvinken
- PRV-05 - Fit: de dagelijkse check-in
- PRV-06 - Fit: gegevens exporteren
- PRV-07 - Fit: het trainingsplan inlezen
- PRV-08 - Fit: de coach per push in de ochtend en de avond
- PRV-09 - Fit: agenda-waarneming van de gekoppelde trainingen

## Stand in v1

Alles staat achter de flag `cc.fit` (uit); de coach heeft ook twee eigen pushflags (uit). Het inlezen van een plan heeft geen ingang buiten toets en proef.

## Wat anders moet dan in v1

- De afbakening besloot: Privé gaat mee zoals het is, in het algemene portaal; alle vijf onderdelen (Groei, Fit, Verbouwing, Financiën en Strategie) gaan mee, afgeschermd met rollen en rechten.
- knelpunt 1: Geen ingang om een Fit-plan in te lezen.
- knelpunt 5: Vaste paden en namen in de code.
- knelpunt 6: Staat in het geheugen van het proces.
- knelpunt 12: Gekopieerde code uit een ander project.
- knelpunt 13: Een vlag die de inventaris niet vindt.

## Hangt af van

Toegang tot de onderdelen van de eigenaar (deze milestone); Achtergrond en AI (pushberichten en achtergrondtaken); Vandaag en dag (de agenda en Je dag).

## Open vragen

Geen.
