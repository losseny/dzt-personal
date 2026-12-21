# Feature: Mailregels en het mailfilter

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-kern](../../../../v1/modules/mail-en-communicatie/mail-kern/mail-kern.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Vaste regels delen binnengekomen mail in tijdens de sync. Het mailfilter herkent gevraagde mail, meelezen en reclame. Een beheerder beheert de regeltabel; een nieuwe regel begint in de schaduw.

## Vervangt uit v1

- MLK-25 - De vaste regels uit het CC
- MLK-26 - Het mailfilter: gevraagd, meelezen, reclame (achter een vlag)
- MLK-27 - De regeltabel beheren

## Stand in v1

De vaste regels draaien in de sync (flag `mail.gmail`); het mailfilter draait in de schaduw (flag `mail.filter`, false); de regeltabel staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: mail-kern gaat mee, maar anders, in het algemene portaal. Het is geen kernmodule.
- knelpunt 7: Dezelfde regel op meer plekken

## Hangt af van

Mailboxen met Gmail verbinden en mail ophalen (deze module); Kantoor voor de lijst van leveranciers.

## Open vragen

Geen.
