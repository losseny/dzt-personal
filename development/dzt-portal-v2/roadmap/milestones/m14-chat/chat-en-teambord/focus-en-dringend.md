# Feature: Focus en Dringend

> **Status:** gepland
> **Milestone:** [Milestone 14: Chat en teambord](../m14-chat.md)
> **Module in v1:** [Chat en teambord](../../../../v1/modules/mail-en-communicatie/chat-en-teambord/chat-en-teambord.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

In de chat ziet een teamlid dat een collega in focus zit. Is het dringend, dan stuurt hij na zijn bericht Dringend en krijgt de collega een push. Na een focus krijgt de collega een samenvatting per push en verdwijnt een afgelopen modus vanzelf.

## Vervangt uit v1

- CHT-22 - Focus zien in de chat
- CHT-23 - Dringend bij een collega in focus
- CHT-24 - De ronde van het teambord: afgelopen modus weg en samenvatting na focus

## Stand in v1

Focus zien en Dringend staan achter de flag `teambord` (false); de ronde draait als taak zonder vlag.

## Wat anders moet dan in v1

- De afbakening besloot: de chat en het teambord gaan mee, de chat anders (eis 11).
- knelpunt 9: Dringend kent de volgorde niet op de server
- knelpunt 10: De samenvatting na focus kan wegvallen
- knelpunt 11: Eigen modus wint van de agenda, ook als die niet focus is

## Hangt af van

Het teambord en de Morning sync (deze module); Berichten schrijven, lezen en erop reageren (deze module); het pushsysteem; Google Agenda.

## Open vragen

Geen.
