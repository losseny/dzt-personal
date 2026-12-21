# Feature: Mail afhandelen: bakken, Klaar en het bord

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-kern](../../../../v1/modules/mail-en-communicatie/mail-kern/mail-kern.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Een gebruiker kiest een bak voor een gesprek met een regel voor de afzender. Hij zet een gesprek op Klaar of heropent het; bij Klaar wordt het ook in Gmail gearchiveerd. Hij ziet waarop hij wacht, plant gesprekken in banen op het bord en beoordeelt een gesprek of maakt er een persoonlijke taak van.

## Vervangt uit v1

- MLK-18 - Een bak kiezen en de afzenderregel
- MLK-19 - Klaar en Heropen
- MLK-20 - Archiveren in Gmail bij Klaar (achter een vlag)
- MLK-21 - Je wacht op
- MLK-22 - Het bord: banen en plannen
- MLK-23 - Beoordelen en een persoonlijke taak

## Stand in v1

Aan; de todo naar Done bij Klaar staat achter `mail.klaar_todo` (false), archiveren achter `mail.archief` (false). Beoordelen staat alleen aan voor `local`, met twee routes zonder scherm.

## Wat anders moet dan in v1

- De afbakening besloot: mail-kern gaat mee, maar anders, in het algemene portaal. Het is geen kernmodule.
- knelpunt 10: Bak en Klaar zonder rol `editor`

## Hangt af van

Mail lezen (deze module); Ketens voor het sluiten van todo's na Klaar; de weging uit mail-weging-en-concepten voor Je wacht op.

## Open vragen

Geen.
