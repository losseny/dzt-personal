# Feature: Mail lezen

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-kern](../../../../v1/modules/mail-en-communicatie/mail-kern/mail-kern.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Een gebruiker ziet zijn mail in een lijst met mappen en tellers, zoekt en laadt meer, opent een Gmail-folder als lijst en opent een gesprek. De tekst van een bericht staat in stukken met links en onderwerp; de HTML van een bericht is op te vragen. Hij zet een gesprek op gelezen of ongelezen, ook in Gmail.

## Vervangt uit v1

- MLK-12 - De lijst: mappen, tellers, zoeken en meer laden
- MLK-13 - Een Gmail-folder als lijst
- MLK-14 - Een gesprek openen
- MLK-15 - De HTML van een bericht
- MLK-16 - Gelezen en ongelezen
- MLK-17 - Gelezen ook in Gmail (achter een vlag)
- MLK-24 - Berichttekst in stukken, links en onderwerp

## Stand in v1

Aan; de lijst is het standaardscherm zolang `mail.werklijst` uit staat. Voor de HTML-route is geen scherm gevonden. Gelezen in Gmail staat achter de flag `mail.gelezen` (false).

## Wat anders moet dan in v1

- De afbakening besloot: mail-kern gaat mee, maar anders, in het algemene portaal. Het is geen kernmodule.
- knelpunt 6: Ongelezen op vier plekken, niet gelijk
- knelpunt 7: Dezelfde regel op meer plekken
- knelpunt 8: Een route zonder scherm en routes uit het pakket zonder gebruiker
- knelpunt 16: De keyset-cursor neemt geen momentopname

## Hangt af van

Mailboxen met Gmail verbinden en mail ophalen (deze module); Zoeken voor het zoeken in de lijst.

## Open vragen

Geen.
