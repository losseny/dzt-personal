# Feature: Mail op toestellen, in het menu en in een los venster

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-kern](../../../../v1/modules/mail-en-communicatie/mail-kern/mail-kern.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Een gebruiker meldt zijn toestellen aan voor push, leest zijn mail offline in Command en ziet bij Mail in het menu een teller. Daarnaast is er een los mailvenster.

## Vervangt uit v1

- MLK-44 - Push: toestellen aanmelden
- MLK-45 - Offline in Command
- MLK-46 - De teller bij Mail in het menu
- MLK-47 - Het losse mailvenster `/mail`

## Stand in v1

Aan; de vlag `cc.push.vraag` (false) wordt alleen getoond. De teller staat aan bij `command`; het losse venster op het portaal alleen voor de eigenaar.

## Wat anders moet dan in v1

- De afbakening besloot: mail-kern gaat mee, maar anders, in het algemene portaal. Het is geen kernmodule.
- knelpunt 7: Dezelfde regel op meer plekken
- knelpunt 12: De uitsluiting van de supportmailbox op twee niveaus
- knelpunt 17: De teller in het menu telt één mailbox

## Hangt af van

Mail lezen (deze module); het pushsysteem; de schil voor het menu.

## Open vragen

Of het losse mailvenster in v2 een eigen scherm blijft naast de mail in het algemene portaal.
