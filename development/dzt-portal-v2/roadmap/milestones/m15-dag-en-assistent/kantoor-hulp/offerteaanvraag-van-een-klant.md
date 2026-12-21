# Feature: Een offerteaanvraag van een klant afhandelen

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-hulp](../../../../v1/modules/command-kantoor-en-assistent/kantoor-hulp/kantoor-hulp.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Het portaal herkent een offerteaanvraag van een klant in de mail en meldt die met een knop en de klant al gekozen. Na Ja gaan er prijsaanvragen per leverancier als concept klaar.

## Vervangt uit v1

- KTH-16 - Een offerteaanvraag van een klant herkennen
- KTH-17 - Melding offerteaanvraag met knop en voorgekozen klant
- KTH-18 - Prijsaanvragen per leverancier als concept

## Stand in v1

Herkennen staat aan; het gevolg staat achter het beleid van de mailacties (schaduw). De melding staat in de schaduw (beleid `prijsaanvraag`); de concepten pas als dat beleid aan staat.

## Wat anders moet dan in v1

- De afbakening besloot: Kantoor-hulp wordt samengevoegd. De onderdelen worden verdeeld over Sales, het ontwikkelportaal en Home.
- Dit onderdeel gaat in v2 bij Sales horen (afbakening).
- knelpunt 4: De koppeling hangt aan tekst
- knelpunt 7: De calculator kent geen stille uren
- knelpunt 8: Leveranciersnamen buiten het recht op tarieven

## Hangt af van

De mailacties van DZT Mail, Sales en de lijst van leveranciers (kantoor-motor, deze milestone).

## Open vragen

Geen.
