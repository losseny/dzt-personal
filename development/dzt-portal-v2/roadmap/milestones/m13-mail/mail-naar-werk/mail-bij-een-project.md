# Feature: Mail bij een project: koppelregel, projectlog en bijlagen

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail naar werk](../../../../v1/modules/mail-en-communicatie/mail-naar-werk/mail-naar-werk.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

De koppelregel hangt een gesprek vanzelf aan een project; in het gespreksblad kiest een gebruiker bij welk project het hoort en ziet hij de klant bij een mailadres. Daarna komt elke mail als regel in het projectlog en gaan de bijlagen naar Drive en Documenten. Een regel is ongedaan te maken. Met Werk project bij vraagt de eigenaar een voorstel en zegt hij Ja of Nee.

## Vervangt uit v1

- MLN-08 - De koppelregel: een gesprek vanzelf aan een project hangen
- MLN-09 - Bij welk project? in het gespreksblad en zijn keuze
- MLN-10 - De klant bij een mailadres
- MLN-11 - Een mailregel in het projectlog
- MLN-12 - Een mailregel of voorstelregel ongedaan maken
- MLN-13 - Werk project bij: een voorstel vragen
- MLN-14 - Ja of Nee op een projectvoorstel
- MLN-15 - Bijlagen van gekoppelde mail naar Drive en Documenten

## Stand in v1

De koppelregel, het projectlog en de bijlagen staan op het beleid `schaduw`; de koppelregel vraagt ook de flag `crm.postgres` (false). De rest staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: mail-naar-werk gaat mee, maar anders, in het algemene portaal.
- knelpunt 1: Twee soorten schakelaars voor hetzelfde patroon
- knelpunt 8: Projectlogregels blijven alleen voor de eigenaar
- knelpunt 11: Een bijlage wordt eerst opgehaald, dan gekeurd op soort
- knelpunt 15: De reden van de koppelregel heeft niet altijd een tekst

## Hangt af van

Mail aan een project, ticket of uren hangen (mail-kern); Projecten (het projectlog en de documenten); Klanten; Drive.

## Open vragen

Geen.
