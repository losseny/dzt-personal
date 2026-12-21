# Feature: Chief als assistent op Vandaag

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-motor](../../../../v1/modules/command-kantoor-en-assistent/kantoor-motor/kantoor-motor.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 9); [assistent](../../../assistent.md)

## Wat de gebruiker kan

De eigenaar krijgt van Chief een opener en snelle antwoorden uit de stand van het portaal, hoort ze voorlezen met een eigen stem en gebruikt vaste werkwoorden, ook als knop bij een rij van Open.

## Vervangt uit v1

- KTM-21 - De opener van Chief
- KTM-22 - Snelle antwoorden uit code
- KTM-23 - De stand als context voor Chief
- KTM-24 - De dagzin van het model
- KTM-25 - Voorlezen met een eigen stem
- KTM-26 - Vaste werkwoorden bij Chief
- KTM-27 - Werkwoordknop bij een rij van Open

## Stand in v1

Aan; de dagzin van het model staat uit. Voorlezen werkt als het stemmodel op de server staat.

## Wat anders moet dan in v1

- De afbakening besloot: het Kantoor gaat mee, maar anders. De admin-agent volgt het Kantoor met Chief op (eis 9).
- knelpunt 2: Staat in het geheugen van het proces
- knelpunt 6: Code die niet draait
- knelpunt 12: De stemcache groeit

## Hangt af van

Vandaag en dag (Open, Je dag en het werkblok) in deze milestone.

## Open vragen

Geen.
