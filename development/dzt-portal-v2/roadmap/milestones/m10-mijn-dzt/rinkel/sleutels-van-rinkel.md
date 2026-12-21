# Feature: De sleutels van de Rinkel-koppeling beheren

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [rinkel](../../../../v1/modules/klanten/rinkel/rinkel.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

Een beheerder maakt een sleutel voor het webhookadres aan, trekt hem in en leest de stand.

## Vervangt uit v1

- RNK-07 - Een sleutel aanmaken
- RNK-08 - Een sleutel intrekken
- RNK-09 - De stand lezen

## Stand in v1

Staat aan, alleen op de server met een script.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal; hangt aan de dienst Rinkel (afbakening).
- `knelpunt 9: Vaste host in het script`
- `knelpunt 10: Sleutelbeheer alleen op de server`
- `knelpunt 11: Het script staat in een andere map`

## Hangt af van

Wie belt er; Geheimen en koppelingen.

## Open vragen

Geen.
