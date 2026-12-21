# Feature: Concepten en de Gmail-koppeling per persoon

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-kern](../../../../v1/modules/mail-en-communicatie/mail-kern/mail-kern.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Een gebruiker koppelt zijn eigen Gmail voor concepten; zijn handtekening komt dagelijks uit Gmail. Via DZT Mail maakt hij concepten met handtekening, werkt hij de conceptenstapel af met Verstuur, Verwijder en Herstel, vraagt hij een AI-concept en maakt hij een mailactie ongedaan. Een gedeelde datumhulp rekent met datums voor deze onderdelen.

## Vervangt uit v1

- MLK-48 - Concepten en handtekeningen in de facade
- MLK-49 - Conceptenstapel, Verstuur, Verwijder en Herstel in de facade
- MLK-50 - AI-concept en mailactie ongedaan in de facade
- MLK-52 - De tweede Gmail-koppeling: concepten per persoon
- MLK-53 - De handtekening uit Gmail
- MLK-54 - Datumhulp uit het Command Center (gedeelde hulp)

## Stand in v1

Aan; bijlagen geven altijd 409. De tweede Gmail-koppeling werkt na koppelen per persoon; de handtekening wordt dagelijks bijgewerkt.

## Wat anders moet dan in v1

- De afbakening besloot: mail-kern gaat mee, maar anders, in het algemene portaal. Het is geen kernmodule.
- knelpunt 1: Twee Gmail-koppelingen naast elkaar
- knelpunt 5: Staat in het geheugen van het proces
- knelpunt 8: Een route zonder scherm en routes uit het pakket zonder gebruiker
- knelpunt 13: Gekopieerde code van buiten de repo

## Hangt af van

Mailboxen met Gmail verbinden en mail ophalen (deze module); de concepten, AI-concepten en de stapel uit mail-weging-en-concepten; de geheimen voor het token per persoon.

## Open vragen

Geen.
