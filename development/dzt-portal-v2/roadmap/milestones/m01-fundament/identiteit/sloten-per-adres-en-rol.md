# Feature: Sloten per adres en per rol

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [identiteit](../../../../v1/modules/platform/identiteit/identiteit.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Op elk adres van het portaal is alleen het eigen deel te bereiken. Voor elke rol (stagiair, partner, marketing, klant en kantoorscherm) is vastgelegd wat die rol mag openen. Het portaal kent een lijst voor iedereen en een lijst voor de eigenaar.

## Vervangt uit v1

- IDT-24 - Slot per adres: op elk adres bestaat alleen zijn eigen deel
- IDT-25 - Het portaal: de lijst voor iedereen en de lijst voor de eigenaar
- IDT-26 - Slot voor de rol stagiair op app.
- IDT-27 - Slot voor de rollen partner, marketing, klant en kantoorscherm

## Stand in v1

Staat aan.

## Wat anders moet dan in v1

- Gaat mee, maar anders: inloggen en rechten gelden voor alle drie de portalen, Neryx en de agents (afbakening).
- Wat blijft van de server zijn de regels per adres en per rol (afbakening, module server).
- knelpunt 3: De sloten zijn lange lijsten van paden in één bestand
- knelpunt 4: De volgorde van de sloten bepaalt de uitkomst

## Hangt af van

Rollen en rechten; toegang per adres en per rol (server).

## Open vragen

Geen.
