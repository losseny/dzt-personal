# Feature: Concepten en handtekeningen

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-weging en concepten](../../../../v1/modules/mail-en-communicatie/mail-weging-en-concepten/mail-weging-en-concepten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Een gebruiker maakt een concept, bewaart het met revisie en een melding bij een conflict, gooit het weg in DZT of zet het in Gmail. Hij beheert zijn handtekeningen en zet er een in een concept. Onder offertes, facturen en opvolgmails staat een vaste handtekening.

## Vervangt uit v1

- MLW-15 - Een concept maken
- MLW-16 - Een concept bewaren met revisie en conflict
- MLW-17 - Een concept weggooien in DZT
- MLW-18 - Handtekeningen beheren en in een concept zetten
- MLW-19 - De vaste handtekening onder offertes, facturen en opvolgmails
- MLW-20 - Een concept in Gmail zetten

## Stand in v1

Aan; het scherm voor een concept maken is doorgestuurd.

## Wat anders moet dan in v1

- De afbakening besloot: de module gaat mee, maar anders, in het algemene portaal.
- knelpunt 1: Geen eigen routes; de module zit verspreid over de facade
- knelpunt 4: Namen, adressen en domeinen hard in de code
- knelpunt 5: Twee handtekeningen voor dezelfde persoon

## Hangt af van

Concepten en de Gmail-koppeling per persoon (mail-kern); Offertes en facturen gebruiken de vaste handtekening.

## Open vragen

Geen.
