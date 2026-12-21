# Feature: Wat er per verloningsmaand wordt uitbetaald

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Payroll](../../../../v1/modules/uren-en-reizen/payroll/payroll.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Het portaal rekent per verloningsperiode van de 17e tot en met de 16e uit welke uren en reiskosten worden uitbetaald aan medewerkers die per uur worden betaald. Training telt voor de helft, schooldagen niet; bonnen worden getoond maar niet geteld. Geen eigen scherm; de eigenaar gebruikt de uitkomst.

## Vervangt uit v1

- PAY-01 - De verloningsperiode van de 17e tot en met de 16e
- PAY-02 - Wie in de payroll meetelt
- PAY-03 - Uit te betalen uren: training voor de helft, schooldagen niet
- PAY-04 - Reiskosten uit de ritten
- PAY-05 - Bonnen tonen zonder ze te tellen

## Stand in v1

Alles staat aan, zonder eigen scherm.

## Wat anders moet dan in v1

- De afbakening besloot: Payroll gaat mee zoals het is.
- knelpunt 1: Wie meetelt staat hard in de code
- knelpunt 2: Training en school herkend op naam en tekst
- knelpunt 4: Uren tellen mee zonder goedkeuring
- knelpunt 9: Km met en zonder vergoeding door elkaar

## Hangt af van

De uren en de weekstand van Uren (Milestone 3); de ritten en de km-tarieven van Ritten en reiskosten; de bonnen van Declaraties (deze milestone).

## Open vragen

Geen.
