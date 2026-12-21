# Feature: Mailacties uitvoeren en ongedaan maken

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail naar werk](../../../../v1/modules/mail-en-communicatie/mail-naar-werk/mail-naar-werk.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

De uitvoerder voert de mailacties uit die de weging heeft vastgelegd: een todo uit de mail, een potlood in de agenda, een factuur- of orderlabel in Gmail, een teamticket, een afsluitconcept, een offertewijziging en heropenen. Een gebruiker maakt een mailactie ongedaan.

## Vervangt uit v1

- MLN-25 - De uitvoerder van mailacties: een todo uit de mail
- MLN-26 - Een potlood in de agenda
- MLN-27 - Factuurlabel en orderlabel in Gmail
- MLN-28 - Een teamticket uit de mail
- MLN-29 - Afsluitconcept, offertewijziging en heropenen uitvoeren
- MLN-30 - Een mailactie ongedaan maken

## Stand in v1

Elke actie volgt haar beleid in de module mail-weging-en-concepten; het potlood vraagt een eigen toestemming, de labels de flag `mail.gmail` (false), het teamticket de flag `werk.schrijver` (false). Ongedaan staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: mail-naar-werk gaat mee, maar anders, in het algemene portaal.
- knelpunt 1: Twee soorten schakelaars voor hetzelfde patroon
- knelpunt 17: Eén bestand met veel taken

## Hangt af van

Mailacties keuren en vastleggen (mail-weging-en-concepten); Kleine to-do's (deze module); Google Agenda; Service voor het teamticket.

## Open vragen

Geen.
