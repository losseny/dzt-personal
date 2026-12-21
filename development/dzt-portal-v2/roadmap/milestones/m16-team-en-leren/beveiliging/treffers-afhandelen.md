# Feature: Treffers afhandelen in Service

> **Status:** gepland
> **Milestone:** [m16-team-en-leren](../m16-team-en-leren.md)
> **Module in v1:** [beveiliging](../../../../v1/modules/platform/beveiliging/beveiliging.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

Het team ziet in Service de lijst Beveiliging met de treffers per klant. Bij een klant met contract komt er een ticket per update, zonder contract een offerte-concept. Het team kan een treffer wegzetten en per apparaat de software en de versie bijhouden. Op Home staat een regel Beveiliging.

## Vervangt uit v1

- BEV-06 - Eén ticket per update bij klanten met contract
- BEV-07 - De lijst Beveiliging in Service
- BEV-08 - Offerte-concept bij een klant zonder contract
- BEV-09 - Een treffer wegzetten (Niet nodig)
- BEV-10 - Software en versie per apparaat lezen en zetten
- BEV-17 - De regel Beveiliging op Home van het portaal

## Stand in v1

De lijst staat aan voor de eigenaar; voor het team alleen in de stand aan. Het ticket per update draait in de schaduw. Software per apparaat staat aan zonder vlag.

## Wat anders moet dan in v1

- Gaat mee zoals het is; in v2 is het een functie voor het team in het algemene portaal (afbakening).
- knelpunt 5: Het scherm geeft bij elke fout dezelfde uitleg
- knelpunt 6: De lijstroute geeft het IP-adres van apparaten mee
- knelpunt 7: Software per apparaat is alleen op het recht afgeschermd
- knelpunt 8: De uiterste datum heeft per plek een ander beginpunt
- knelpunt 9: Werkdagen tellen zonder feestdagen, het mailvenster met
- knelpunt 10: De raming is een keuze en geen meting; hij bepaalt de offerte
- knelpunt 12: Een update wordt herkend aan de ruwe naam van de fabrikant
- knelpunt 15: Weggezet is niet terug te zetten, twee vlaggen hebben geen opdracht
- knelpunt 19: De bron `neryx` voor softwareversies wordt nergens geschreven

## Hangt af van

Tickets in Service; Care-contracten; het offerte-concept van Sales; Home.

## Open vragen

Geen.
