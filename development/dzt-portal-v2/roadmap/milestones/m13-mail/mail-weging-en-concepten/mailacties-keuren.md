# Feature: Mailacties keuren en vastleggen

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-weging en concepten](../../../../v1/modules/mail-en-communicatie/mail-weging-en-concepten/mail-weging-en-concepten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md); [eisen](../../../eisen.md), eis 8; [de assistent](../../../assistent.md)

## Wat de gebruiker kan

Uit de weging volgen mailacties: urgent bij een offerteaanvraag, een potlood voor een afspraak met een vaste datum, de offertetodo heropenen, inkoopfactuur, inkoopstatus, verzendmail en offertewijziging. De code keurt elke actie en legt haar vast. De dag van een agenda-item wordt uit een zin gelezen. Een beheerder zet per actie het beleid op uit, schaduw of aan.

## Vervangt uit v1

- MLW-09 - Mailacties keuren en vastleggen
- MLW-10 - Urgent en hoge prioriteit bij een offerteaanvraag van een klant
- MLW-11 - Potlood: een afspraak met een vaste datum keuren
- MLW-12 - De offertetodo heropenen
- MLW-13 - Inkoopfactuur, inkoopstatus, verzendmail en offertewijziging vanuit de actieronde
- MLW-14 - Het beleid van de mailacties zetten
- MLW-46 - De dag uit een zin lezen (agenda-item van een collega)

## Stand in v1

Per sleutel uit, schaduw of aan in `mail_actie_beleid`; nieuwe acties beginnen in de schaduw. Het beleid zetten kan alleen met een script. De lezing van de dag draait als bibliotheek binnen MLW-09, met het beleid `agenda` op schaduw.

## Wat anders moet dan in v1

- De afbakening besloot: de module gaat mee, maar anders, in het algemene portaal.
- De afbakening besloot: de weging en de concepten overlappen met de assistent die mail gaat organiseren (eis 8).
- knelpunt 12: Opmerkingen "ponytail" in de code
- knelpunt 17: Twee lijsten bepalen wat aan kan
- knelpunt 18: De lezing van de dag is een kopie die hier niet gewijzigd mag worden
- knelpunt 20: Het agenda-item krijgt in v1 nooit een zeker anker
- knelpunt 21: Een lezing op woordenlijsten
- knelpunt 22: Een voornaam hard in de lezing

## Hangt af van

Binnengekomen mail wegen (deze module); Mailacties uitvoeren en ongedaan maken (mail-naar-werk); inkoop, orders en ontvangst; Kantoor voor het herkennen van een aanvraag.

## Open vragen

Geen.
