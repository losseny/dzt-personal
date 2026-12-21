# Feature: Bonnen beoordelen

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Declaraties](../../../../v1/modules/uren-en-reizen/declaraties/declaraties.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Privébonnen van medewerkers worden vanzelf akkoord gegeven tot een grens per dag; de rest wacht op de eigenaar. Na een wijziging wordt een bon opnieuw beoordeeld. De eigenaar ziet het blok Bonnen: akkoord en geeft akkoord, wijst af of maakt dat ongedaan.

## Vervangt uit v1

- DEC-16 - Bonnen vanzelf beoordelen tot de grens per dag
- DEC-17 - Opnieuw beoordelen na een wijziging
- DEC-18 - Het blok Bonnen: akkoord
- DEC-19 - Akkoord geven, afwijzen of ongedaan maken

## Stand in v1

Alles staat aan. Het beoordelen tot de grens heeft geen scherm; het blok Bonnen: akkoord is alleen voor de eigenaar.

## Wat anders moet dan in v1

- De afbakening besloot: Declaraties gaat mee zoals het is.
- knelpunt 8: Afgewezen staat in de database als stand, niet als einde
- knelpunt 9: De eigenaar wordt op twee manieren herkend

## Hangt af van

Een bon inleveren en bijhouden (deze milestone); het scherm Ritten en bonnen (deze milestone).

## Open vragen

Geen.
