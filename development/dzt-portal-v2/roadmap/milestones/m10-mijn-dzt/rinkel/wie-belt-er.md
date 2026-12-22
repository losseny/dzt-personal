# Feature: Wie belt er

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [rinkel](../../../../v1/modules/klanten/rinkel/rinkel.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

Als een klant belt, krijgt de collega die opneemt een regel in de inbox met de klant en, als die bekend is, de contactpersoon. Het nummer van de beller wordt niet bewaard.

## Vervangt uit v1

- RNK-01 - De webhook ontvangen en de afzender toetsen
- RNK-02 - Een telefoonnummer gelijk maken
- RNK-03 - De beller aan een klant koppelen
- RNK-04 - Een inkomend gesprek van een klant bewaren
- RNK-05 - Oude gesprekken opruimen
- RNK-06 - Een inboxregel bij wie opneemt

## Stand in v1

Staat aan, zonder flag; de bron van de klantgegevens hangt af van `crm.postgres`.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal; hangt aan de dienst Rinkel (afbakening).
- `knelpunt 1: De afzenderadressen staan vast in de code`
- `knelpunt 2: Antwoord vóór verwerking`
- `knelpunt 3: Volgorde van twee gebeurtenissen`
- `knelpunt 4: Opruimen hangt aan het volgende gesprek`
- `knelpunt 5: Herkenning hangt aan een andere module`
- `knelpunt 6: Nederland als aanname`
- `knelpunt 7: Eén naam bij meer contactpersonen`
- `knelpunt 8: Het team aan het e-maildomein`
- `knelpunt 12: De route niet in de inventaris`

## Hangt af van

Klanten (contactpersonen met telefoonnummer); de inbox (Zoeken en inbox).

## Open vragen

- Losseny, 22 december 2026: *"we gaan geen call of screenshare functionaliteiten in bouwen"*. Op de vraag of deze melding ook weg moet: *"die mag blijven"* (dezelfde dag). De feature gaat dus mee.

Geen.
