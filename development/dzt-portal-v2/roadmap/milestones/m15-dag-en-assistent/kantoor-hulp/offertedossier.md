# Feature: Het offertedossier bij een offerte

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-hulp](../../../../v1/modules/command-kantoor-en-assistent/kantoor-hulp/kantoor-hulp.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Wie tarieven mag lezen, ziet bij een offerte het dossier: de klantaanvraag, de prijsaanvragen en de volgende stap. Een oude klantaanvraag is met de hand te koppelen. De calculator vult het dossier, de lijst toont de open dossiers en de secretaris meldt elke dag welke dossiers aandacht nodig hebben.

## Vervangt uit v1

- KTH-01 - Het offertedossier bij een offerte lezen
- KTH-02 - Een oude klantaanvraag met de hand koppelen
- KTH-10 - De calculator vult het dossier
- KTH-11 - De lijst van open dossiers met de volgende stap
- KTH-12 - De dagmelding van de secretaris over dossiers

## Stand in v1

Aan; in feite alleen voor de eigenaar (`tarief.lezen`). De calculator die het dossier vult staat in de schaduw (beleid `dossierofferte`); de dagmelding loopt met de motor.

## Wat anders moet dan in v1

- De afbakening besloot: Kantoor-hulp wordt samengevoegd. De onderdelen worden verdeeld over Sales, het ontwikkelportaal en Home.
- Dit onderdeel gaat in v2 bij Sales horen (afbakening).
- knelpunt 2: Een stand die gelezen wordt maar nergens geschreven
- knelpunt 4: De koppeling hangt aan tekst
- knelpunt 8: Leveranciersnamen buiten het recht op tarieven
- knelpunt 9: Het dossier van één offerte ongeacht de status
- knelpunt 10: Namen en adressen in de code

## Hangt af van

Sales (offertes) en de motor van het Kantoor (kantoor-motor, deze milestone); de mailacties van DZT Mail.

## Open vragen

Geen.
