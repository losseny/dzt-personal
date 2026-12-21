# Feature: De dossierronde: een notitie vanzelf verwerken

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Notities](../../../../v1/modules/command-kantoor-en-assistent/notities/notities.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Na het opslaan verwerkt een ronde de notitie: er komen vragen, todo's en mailvoorstellen uit, met of zonder Ja. Stappen gaan op Ja naar een projecttaak of Kleine to-do's. Na verwerking krijgt de schrijver een push.

## Vervangt uit v1

- NOT-17 - De AI-check: vragen en todo's uit een notitie
- NOT-18 - Een todo-voorstel uit de AI-check: Ja of Nee
- NOT-22 - De dossierronde: een notitie vanzelf verwerken
- NOT-23 - Todo zonder Ja
- NOT-24 - Mailvoorstellen uit een notitie
- NOT-25 - Push na verwerking
- NOT-26 - Stappen op Ja naar een projecttaak of Kleine to-do's

## Stand in v1

De dossierronde, todo zonder Ja en de push staan aan (`notitie.dossier`, `notitie.autotodo`, `cc.push.dossier`). Mailvoorstellen staan uit (`notitie.mailvoorstel`). De AI-check wordt niet aangeroepen (beleid `notitietodo` in de schaduw).

## Wat anders moet dan in v1

- De afbakening besloot: Notities gaat mee zoals het is. De notities uit Notion vervallen als Notion wordt opgezegd.
- knelpunt 1: Code en scherm voor onderdelen die niet meer draaien
- knelpunt 2: Twee rondes met dezelfde kolommen
- knelpunt 3: Lege mailregel zonder vervolg
- knelpunt 4: Kolommen en standen zonder gebruik
- knelpunt 6: Ontdubbelen op tekst
- knelpunt 7: De controle op een mail aan een derde is woordgebaseerd

## Hangt af van

Het model (achtergrond-en-ai), Projecten (projecttaken), de todo's (vandaag-en-dag) en DZT Mail.

## Open vragen

Geen.
