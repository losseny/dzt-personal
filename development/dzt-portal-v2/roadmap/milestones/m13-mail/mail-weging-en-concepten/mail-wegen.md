# Feature: Binnengekomen mail wegen

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-weging en concepten](../../../../v1/modules/mail-en-communicatie/mail-weging-en-concepten/mail-weging-en-concepten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md); [eisen](../../../eisen.md), eis 8; [de assistent](../../../assistent.md)

## Wat de gebruiker kan

Een model weegt binnengekomen mail: bak, urgent, vraag, soort, privé en werkitems. De code keurt elk oordeel. Vergeten mail wordt alsnog gewogen; reisbevestigingen en de regeltabel wegen zonder model. Het afzendergeheugen onthoudt per afzender de keuze van de gebruiker.

## Vervangt uit v1

- MLW-01 - De weegronde: binnengekomen mail wegen met het model
- MLW-02 - De keuring van een weging
- MLW-03 - Werkitems uit de weging
- MLW-04 - Vergeten mail wegen
- MLW-05 - Reisbevestiging en regeltabel: wegen zonder model
- MLW-06 - Het afzendergeheugen

## Stand in v1

De weegronde staat achter de flag `mail.weging` (false), live achter `mail.weging.live` (false). Het afzendergeheugen draait in de schaduw (flag `mail.afzender`, true); live achter `mail.afzender.live` (false).

## Wat anders moet dan in v1

- De afbakening besloot: de module gaat mee, maar anders, in het algemene portaal.
- De afbakening besloot: de weging en de concepten overlappen met de assistent die mail gaat organiseren (eis 8).
- knelpunt 3: Staat in het geheugen van het proces
- knelpunt 6: Eén weging per gesprek
- knelpunt 7: Privé is een woordenlijst plus het oordeel van het model
- knelpunt 12: Opmerkingen "ponytail" in de code
- knelpunt 15: Het afzendergeheugen kijkt naar de keuze van elke mens

## Hangt af van

Mail-kern (de mail, de regeltabel en de vaste regels); De AI-aanroep en de dagbudgetten (deze module).

## Open vragen

Of de weging in v2 bij de assistent hoort of in het portaal blijft; de assistent noemt MLW-01 tot en met MLW-09 als "mail organiseren" ([de assistent](../../../assistent.md)).
