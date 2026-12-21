# Feature: De motor en de meldingen van het Kantoor

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-motor](../../../../v1/modules/command-kantoor-en-assistent/kantoor-motor/kantoor-motor.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md); [eisen](../../../eisen.md) (eis 9); [assistent](../../../assistent.md)

## Wat de gebruiker kan

Een motor met een wachtrij laat het model antwoorden en meldingen doen, zoals bij een nieuwe vraag of een nieuw ticket. Voorstellen vervallen als de mail al is afgehandeld. Een beheerder zet de meldingen aan of uit.

## Vervangt uit v1

- KTM-36 - De motor: wachtrij en tik
- KTM-37 - Meldingen: nieuwe vraag en nieuw ticket
- KTM-38 - Overige meldingen in de meldronde
- KTM-39 - Voorstellen laten vervallen bij een afgehandelde mail
- KTM-40 - Modelaanroep zonder gereedschap

## Stand in v1

De motor staat achter `kantoor.motor` (uit), de meldingen achter `kantoor.meldingen` (uit) en flags per melding; pushes gaan niet. Laten vervallen en de modelaanroep staan aan.

## Wat anders moet dan in v1

- De afbakening besloot: het Kantoor gaat mee, maar anders. De admin-agent volgt het Kantoor met Chief op (eis 9).
- knelpunt 2: Staat in het geheugen van het proces
- knelpunt 6: Code die niet draait
- knelpunt 7: De daglimiet telt niet alles

## Hangt af van

De achtergrondtaken en de modelaanroep (achtergrond-en-ai) en DZT Mail.

## Open vragen

Geen.
