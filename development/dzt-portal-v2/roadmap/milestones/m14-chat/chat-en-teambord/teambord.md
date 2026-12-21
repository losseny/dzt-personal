# Feature: Het teambord en de Morning sync

> **Status:** gepland
> **Milestone:** [Milestone 14: Chat en teambord](../m14-chat.md)
> **Module in v1:** [Chat en teambord](../../../../v1/modules/mail-en-communicatie/chat-en-teambord/chat-en-teambord.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Een teamlid ziet op het scherm Team per collega plek, modus en "bezig met" en zet zijn eigen modus (Focus, In gesprek, Onderweg, Afwezig). De Morning sync toont per collega het werk van de dag. Een beheerder zet het teambord aan voor het team of voor losse accounts.

## Vervangt uit v1

- CHT-19 - Wie het teambord heeft
- CHT-20 - De tegels van het teambord lezen
- CHT-21 - De eigen modus zetten
- CHT-25 - Morning sync
- CHT-26 - Het teambord op het scherm Team
- CHT-27 - De schakelaar van het teambord op de server

## Stand in v1

Achter de flags `teambord`, `teambord.team` (false) en `teambord.account:<id>`; de schakelaar op de server staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: het teambord gaat mee, in het algemene portaal.
- knelpunt 1: Twee kringen voor hetzelfde team
- knelpunt 7: Verversen door steeds te vragen
- knelpunt 13: Dezelfde set op twee plekken
- knelpunt 16: De stagiair ziet een aantal
- knelpunt 17: Namen en adressen in de code
- knelpunt 20: Het scherm Team laadt opnieuw

## Hangt af van

Profiel en team (plek, agenda van vandaag); Werk en Projecten (open werk voor de Morning sync); Uren (de timer voor "bezig met"); Google Agenda.

## Open vragen

Geen.
