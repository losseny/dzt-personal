# Feature: Neryx leest en vult de documentatie aan

> **Status:** gepland
> **Milestone:** [Milestone 9: Rond de projecten: documenten, uitvoering en verslagen](../m09-rond-projecten.md)
> **Module in v1:** [Project-documenten](../../../../v1/modules/werk/project-documenten/project-documenten.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md); [eisen, eis 5 en 6](../../../eisen.md); [het portaal in drie delen](../../../drie-portalen.md)

## Wat de gebruiker kan

Een Neryx-box op het netwerk van een klant leest met een eigen sleutel de apparaten van zijn project en meldt wat hij op het netwerk ziet. Een bekend apparaat wordt bijgewerkt, een onbekend apparaat wordt een voorstel dat het team toevoegt of negeert. Een beheerder maakt boxen aan, trekt ze in en zet de schakelaars.

## Vervangt uit v1

- PDO-43 - Neryx leest de documentatie
- PDO-44 - Neryx meldt wat het op het netwerk ziet
- PDO-45 - Gevonden op het netwerk: toevoegen of negeren
- PDO-46 - Neryx-boxen en schakelaars beheren

## Stand in v1

Achter de vlaggen `neryx.doc` en `neryx.doc.schrijven`, die uit beginnen. Het beheer van de boxen is een script op de server.

## Wat anders moet dan in v1

- De afbakening besloot: Project-documenten gaat mee zoals het is, in het algemene portaal.
- De afbakening besloot: de documentatie die een Neryx-box leest en aanvult hoort bij de toegang voor Neryx (eis 5 en 6).
- knelpunt 10: Twijfel van Neryx is nergens te zien
- knelpunt 11: De rem van Neryx staat in het geheugen
- knelpunt 12: Herkennen op MAC ook als deel van een serienummer

## Hangt af van

De documentatie van de apparaten van een project bijhouden (deze module) en de toegang voor Neryx met een sleutel per box (eis 6).

## Open vragen

Geen.
