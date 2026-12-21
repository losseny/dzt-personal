# Feature: De werklijst

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-kern](../../../../v1/modules/mail-en-communicatie/mail-kern/mail-kern.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Een gebruiker ziet in de werklijst wat hij met zijn mail moet doen. Hij deelt zelf in wat nog niet beoordeeld is, voert een actie uit op een werkitem of maakt die ongedaan, kiest andere tijden voor een afspraak, plant in de agenda, zet een werkblok en stuurt een herinnering bij Je wacht op. Hij zoekt relaties en ziet hun relatiebeeld. Het vangnet houdt de werklijst gelijk met Gmail en volgt wat verstuurd of weggegooid is.

## Vervangt uit v1

- MLK-33 - Het vangnet: gelijk met Gmail
- MLK-34 - De werklijst lezen
- MLK-35 - Zelf indelen vanuit Nog niet beoordeeld
- MLK-36 - Een actie op een werkitem
- MLK-37 - Een werkitem ongedaan maken
- MLK-38 - Andere tijden voor een afspraak
- MLK-39 - Plan in agenda
- MLK-40 - Werkblok vanuit de werklijst
- MLK-41 - Herinnering bij Je wacht op
- MLK-42 - Verstuurd en weggegooid volgen
- MLK-43 - Relaties zoeken en het relatiebeeld

## Stand in v1

Aan op `#werk`; als standaardscherm achter `mail.werklijst` (false). Plan in agenda vraagt de toestemming voor het potlood; de vergelijking van het vangnet vraagt `mail.gmail`.

## Wat anders moet dan in v1

- De afbakening besloot: mail-kern gaat mee, maar anders, in het algemene portaal. Het is geen kernmodule.
- De afbakening besloot: de weging en de concepten overlappen met de assistent die mail gaat organiseren (eis 8).
- knelpunt 5: Staat in het geheugen van het proces
- knelpunt 9: Onbereikbare regel
- knelpunt 15: De werklijst schrijft bij lezen

## Hangt af van

Mail lezen (deze module); de weging en de concepten uit mail-weging-en-concepten; het werkblok uit mail-naar-werk; Google Agenda.

## Open vragen

Geen.
