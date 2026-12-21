# Feature: Werkblokken in de agenda

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail naar werk](../../../../v1/modules/mail-en-communicatie/mail-naar-werk/mail-naar-werk.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

De planblokronde zet tijd voor een zaak uit de mail als werkblok in een vrij slot van de agenda en leert hoe lang zo'n blok duurt. Een gebruiker plant ook op zijn eigen klik: hij krijgt een voorstel, zet het werkblok of haalt het weg voor een todo, stap of leerstuk. De werklijst toont de werkblokken per gesprek. Dagen die niet gepland werden en feestdagen, vrij en sport tellen mee.

## Vervangt uit v1

- MLN-16 - De planblokronde: werkblokken in de agenda
- MLN-17 - De agenda indelen en een vrij slot zoeken
- MLN-18 - De duur van een werkblok leren
- MLN-19 - Dagen die niet gepland werden
- MLN-20 - Inplannen op zijn klik: een voorstel
- MLN-21 - Inplannen op zijn klik: het werkblok zetten
- MLN-22 - Een werkblok van een todo, stap of leerstuk weghalen
- MLN-23 - Werkblokken per gesprek voor de werklijst
- MLN-24 - Feestdagen, vrij en sport: gedeelde regels

## Stand in v1

De planblokronde en het leren van de duur staan op het beleid `planblok` (`schaduw`); inplannen op de eigen klik en de gedeelde regels staan aan.

## Wat anders moet dan in v1

- De afbakening besloot: mail-naar-werk gaat mee, maar anders, in het algemene portaal.
- knelpunt 1: Twee soorten schakelaars voor hetzelfde patroon
- knelpunt 9: Het leren van de duur is niet per persoon
- knelpunt 10: Staat in het geheugen van het proces
- knelpunt 16: Meer werkblokken voor dezelfde todo of stap
- knelpunt 18: Kringen tussen bestanden

## Hangt af van

Google Agenda en het potlood; het vertrekadres en de routes; Uren (de fysieke plek); de werklijst (mail-kern).

## Open vragen

De gedeelde regels voor feestdagen, vrij en sport worden door veel andere modules gebruikt; waar ze in v2 horen, is niet besloten.
