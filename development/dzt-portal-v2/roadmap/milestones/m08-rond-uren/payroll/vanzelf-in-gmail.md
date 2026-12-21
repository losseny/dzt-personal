# Feature: Vanzelf als concept in Gmail

> **Status:** gepland
> **Milestone:** [Milestone 8: Rond de uren: ritten, declaraties, verlof en payroll](../m08-rond-uren.md)
> **Module in v1:** [Payroll](../../../../v1/modules/uren-en-reizen/payroll/payroll.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Op de 17e om 09:00 zet het portaal de voorstellen vanzelf als concept in Gmail van de eigenaar, met een waarschuwing als een week niet is goedgekeurd. De uitkomst van de taak wordt gelogd. Versturen blijft een klik van de eigenaar.

## Vervangt uit v1

- PAY-12 - Vanzelf als concept in Gmail op de 17e om 09:00
- PAY-13 - Waarschuwing bij een week die niet is goedgekeurd
- PAY-14 - Uitkomst en log van de taak

## Stand in v1

Vanzelf in Gmail en de waarschuwing staan achter de flag `payroll.gmail.auto` (beginwaarde true); het log van de taak staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: Payroll gaat mee zoals het is.
- knelpunt 4: Uren tellen mee zonder goedkeuring
- knelpunt 5: De waarschuwing kan mee naar de ontvanger
- knelpunt 6: Eén poging, geen melding
- knelpunt 7: Gmail hangt aan de maandronde
- knelpunt 11: De waarschuwing zonder nieuwe revisie
- knelpunt 12: Commentaar en code lopen uiteen

## Hangt af van

Het voorstel voor het salarisbureau en de medewerker (deze milestone); de Gmail-koppeling van Mail.

## Open vragen

Geen.
