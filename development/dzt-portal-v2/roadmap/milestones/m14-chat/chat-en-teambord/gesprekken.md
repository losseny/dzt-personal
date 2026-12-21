# Feature: Gesprekken met collega's en groepen

> **Status:** gepland
> **Milestone:** [Milestone 14: Chat en teambord](../m14-chat.md)
> **Module in v1:** [Chat en teambord](../../../../v1/modules/mail-en-communicatie/chat-en-teambord/chat-en-teambord.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md); [eisen](../../../eisen.md), eis 11; [de chat](../../../chat.md)

## Wat de gebruiker kan

Een teamlid ziet zijn gesprekken en de collega's met wie hij kan chatten, begint een gesprek met één collega of een groep met een naam en opent en ververst een gesprek. De chat staat in het menu met een teller en een chat-icoon. Alleen wie in een gesprek zit, leest het.

## Vervangt uit v1

- CHT-01 - Toegang tot de chat
- CHT-02 - Gesprekken en collega's lezen
- CHT-03 - Een gesprek beginnen
- CHT-04 - Een gesprek openen en verversen
- CHT-17 - Het scherm Chat in Werk
- CHT-18 - Chat in het menu, de teller en het chat-icoon

## Stand in v1

De chat en het scherm Chat in de Werk-schil staan aan. Chat in het menu, de teller en het chat-icoon staan achter de flag `teambord` (false).

## Wat anders moet dan in v1

- De afbakening besloot: de chat gaat mee, maar anders, in het algemene portaal; ze moet naar het niveau van Discord (eis 11). Kanalen zijn niet per se nodig; voor nu alleen voor het team.
- knelpunt 1: Twee kringen voor hetzelfde team
- knelpunt 2: De chat is aan, het menu staat achter een vlag
- knelpunt 5: Een gesprek ligt vast
- knelpunt 6: Geen weg naar oudere berichten
- knelpunt 7: Verversen door steeds te vragen

## Hangt af van

De inbox en het berichtencentrum (module zoeken-en-inbox) voor de teller; de schil voor het menu; de rollen en rechten van het platform.

## Open vragen

Wat Discord-niveau precies inhoudt, wordt later uitgewerkt ([de chat](../../../chat.md)).
