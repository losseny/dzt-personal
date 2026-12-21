# Feature: Mail aan een project, ticket of uren hangen

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-kern](../../../../v1/modules/mail-en-communicatie/mail-kern/mail-kern.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Een gebruiker hangt een gesprek aan een project, een ticket of een Linear-issue en boekt uren op een gesprek. Op het project en de klantkaart staat een vak Mail. Claude kan mail zoeken, lezen en koppelen. Bij een gekoppeld gesprek vraagt de eigenaar een projectvoorstel met Werk project bij.

## Vervangt uit v1

- MLK-28 - Een gesprek aan een project hangen
- MLK-29 - Uren boeken op een gesprek
- MLK-30 - Een gesprek aan een ticket of Linear-issue hangen
- MLK-31 - Het vak Mail op project en klantkaart
- MLK-32 - De koppeling voor Claude: zoeken, lezen en koppelen
- MLK-51 - Werk project bij (projectvoorstel) in de facade

## Stand in v1

Aan; het vak Mail en Werk project bij alleen voor de eigenaar. Een ticket loopt via `portaalLeest`; Linear staat achter `mail.linear` (false).

## Wat anders moet dan in v1

- De afbakening besloot: mail-kern gaat mee, maar anders, in het algemene portaal. Het is geen kernmodule.
- Eis 7: de koppeling voor agents heeft rechten per rol ([eisen](../../../eisen.md)).
- knelpunt 14: Twee wegen voor een ticket

## Hangt af van

Mail lezen (deze module); Projecten, Service, Uren en Klanten; de koppelregel en het projectvoorstel uit mail-naar-werk.

## Open vragen

Of Linear in v2 nog een weg is naast de tickets van Service.
