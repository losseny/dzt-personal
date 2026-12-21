# Feature: Berichten schrijven, lezen en erop reageren

> **Status:** gepland
> **Milestone:** [Milestone 14: Chat en teambord](../m14-chat.md)
> **Module in v1:** [Chat en teambord](../../../../v1/modules/mail-en-communicatie/chat-en-teambord/chat-en-teambord.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md); [eisen](../../../eisen.md), eis 11; [de chat](../../../chat.md)

## Wat de gebruiker kan

Een lid van een gesprek schrijft berichten, ziet wie ze las en krijgt een melding in de inbox bij een nieuw bericht. Hij noemt een collega met @naam, reageert met een emoji, antwoordt in een draadje en ziet wie aan het typen is. Berichten worden een jaar bewaard.

## Vervangt uit v1

- CHT-05 - Een bericht schrijven
- CHT-06 - Gelezen zetten en zien wie las
- CHT-07 - Melding in de inbox bij een nieuw bericht
- CHT-08 - Een collega noemen met @naam
- CHT-09 - Reageren met een emoji
- CHT-10 - Draadjes
- CHT-11 - Is aan het typen
- CHT-12 - Een jaar bewaren: oude berichten opruimen

## Stand in v1

Alles staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: de chat moet alles rond berichten kunnen op het niveau van Discord (eis 11).
- knelpunt 3: Bewaren hangt aan schrijven
- knelpunt 4: Toestand in het geheugen van één proces
- knelpunt 8: Gelezen keurt het bericht-id niet
- knelpunt 12: @naam op voornaam
- knelpunt 13: Dezelfde set op twee plekken

## Hangt af van

Gesprekken met collega's en groepen (deze module); de inbox (module zoeken-en-inbox) voor de meldingen.

## Open vragen

Welke dingen rond berichten uit Discord erbij moeten, wordt later uitgewerkt ([de chat](../../../chat.md)).
