# Feature: De bundel van bonnen per verloningsmaand

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Declaraties](../../../../v1/modules/uren-en-reizen/declaraties/declaraties.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

De eigenaar krijgt een dagmail over open bonnen. Eén keer per verloningsmaand wordt de bundel van bonnen vastgelegd en per mail verstuurd; een ronde elk uur houdt dat bij. De eigenaar ziet de stand van de bundel en zet de bundel op de pc met een commando aan of uit.

## Vervangt uit v1

- DEC-20 - De dagmail aan de eigenaar
- DEC-21 - De stand van de bundel per verloningsmaand
- DEC-22 - De bundel vastleggen en versturen
- DEC-23 - De ronde elk uur
- DEC-24 - De bundel instellen met een commando

## Stand in v1

De dagmail en het versturen van de bundel staan achter de schakelaar `declaratie_bundel.aan` (beginwaarde aan); met de schakelaar uit draait het versturen in de schaduw. De ronde elk uur staat aan; instellen kan alleen op de pc.

## Wat anders moet dan in v1

- De afbakening besloot: Declaraties gaat mee zoals het is.
- knelpunt 5: Een bundelrij die op `bezig` of `onbekend` blijft staan, gaat nooit vanzelf verder
- knelpunt 6: Een mislukte dagmail komt pas de volgende dag terug
- knelpunt 7: Een concept zonder actie houdt de bundel van de maand tegen
- knelpunt 14: De beginwaarde van de schakelaar is aan, met adressen in de migratie

## Hangt af van

Payroll voor de verloningsperiode en de PDF (deze milestone); Facturen voor de PDF (Milestone 5).

## Open vragen

Geen.
