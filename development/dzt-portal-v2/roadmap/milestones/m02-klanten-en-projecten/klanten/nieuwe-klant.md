# Feature: Nieuwe klant?

> **Status:** gepland
> **Milestone:** [m02-klanten-en-projecten](../m02-klanten-en-projecten.md)
> **Module in v1:** [klanten](../../../../v1/modules/klanten/klanten/klanten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

De eigenaar ziet signalen van mogelijke nieuwe klanten uit mail en kiest per signaal: een klant maken, het bij een bestaande klant zetten of nee. Een script zet de onderdelen aan of uit.

## Vervangt uit v1

- KLA-31 - Signalen Nieuwe klant? lezen
- KLA-32 - Maak klant of Hoort bij
- KLA-33 - Nee, geen klant
- KLA-34 - De schakelaar van Nieuwe klant?

## Stand in v1

Achter de flag `klant.signaal` (false); het lezen draait in de schaduw (`klant.signaal.schaduw` true). De schakelaar is een script.

## Wat anders moet dan in v1

- Gaat mee zoals het is; klanten is een kernmodule die bijna elke module leest (afbakening).
- `knelpunt 6: Herkennen op naam en tekst`
- `knelpunt 7: Namen en gegevens in de code`
- `knelpunt 12: Rechten met een andere naam`
- `knelpunt 13: Een regel twee keer`

## Hangt af van

Mail (de koppelregel en de herkenning van privé-mail); Kantoor-motor (de lijst van leveranciers); Projecten; Home (de teller).

## Open vragen

Geen.
