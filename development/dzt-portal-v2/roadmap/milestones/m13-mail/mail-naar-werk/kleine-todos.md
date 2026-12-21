# Feature: Kleine to-do's

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail naar werk](../../../../v1/modules/mail-en-communicatie/mail-naar-werk/mail-naar-werk.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Een gebruiker maakt een losse todo of een todo uit een gesprek en heropent een todo. De to-do's staan in het portaal. Een beheerder importeert to-do's en zet de overstap.

## Vervangt uit v1

- MLN-31 - Een losse todo, een todo uit het gesprek of heropenen
- MLN-32 - Kleine to-do's in PostgreSQL of Notion
- MLN-33 - De import en de overstap van to-do's

## Stand in v1

Aan; of de to-do's in PostgreSQL of in Notion staan, hangt af van de flag `todo.postgres` (false). De import en de overstap zijn een opdrachtregel.

## Wat anders moet dan in v1

- De afbakening besloot: mail-naar-werk gaat mee, maar anders, in het algemene portaal.
- De afbakening besloot: de todo's in Notion vervallen als Notion wordt opgezegd.
- knelpunt 3: De to-do-controle van de mailronde leest alleen de tabel
- knelpunt 12: Kleine to-do's lezen de hele tabel per vraag
- knelpunt 13: Twee plekken voor Kleine to-do's

## Hangt af van

Vandaag en Je dag, notities, dossier en PO maken ook todo's via deze feature; het teambord leest ze.

## Open vragen

Of de import en de overstap uit Notion in v2 nog nodig zijn, nu de gegevens van Notion verhuizen.
