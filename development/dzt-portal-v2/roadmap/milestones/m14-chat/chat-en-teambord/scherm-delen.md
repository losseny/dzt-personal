# Feature: Scherm delen in een gesprek

> **Status:** gepland
> **Milestone:** [Milestone 14: Chat en teambord](../m14-chat.md)
> **Module in v1:** [Chat en teambord](../../../../v1/modules/mail-en-communicatie/chat-en-teambord/chat-en-teambord.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md); [eisen](../../../eisen.md), eis 11

## Wat de gebruiker kan

In een gesprek met één collega start een teamlid het delen van zijn scherm en stopt het weer; de collega kijkt mee.

## Vervangt uit v1

- CHT-13 - Scherm delen starten en stoppen
- CHT-14 - Meekijken: de signalen tussen twee browsers

## Stand in v1

Achter de flag `scherm.delen` (false).

## Wat anders moet dan in v1

- De afbakening besloot: de chat gaat mee, maar anders, op het niveau van Discord (eis 11).
- knelpunt 4: Toestand in het geheugen van één proces
- knelpunt 14: Scherm delen werkt alleen op hetzelfde netwerk
- knelpunt 15: Verlopen alleen bij lezen

## Hangt af van

Gesprekken met collega's en groepen (deze module).

## Open vragen

Hoort scherm delen bij het Discord-niveau dat voor de chat is afgesproken; de uitwerking daarvan volgt later ([de chat](../../../chat.md)).
