# Feature: Concepten met AI

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-weging en concepten](../../../../v1/modules/mail-en-communicatie/mail-weging-en-concepten/mail-weging-en-concepten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md); [eisen](../../../eisen.md), eis 8; [de assistent](../../../assistent.md)

## Wat de gebruiker kan

Het model schrijft concepten: vanzelf als antwoordvoorstel, op verzoek, als opdracht, als herinnering op Je wacht op en als afsluiting bij een afgewezen offerte. Elk AI-concept wordt gekeurd met zijn context; een privétoets houdt privégesprekken buiten. Een lichter model kan in de schaduw worden gemeten.

## Vervangt uit v1

- MLW-21 - De automatische conceptronde: een antwoordvoorstel
- MLW-22 - AI-concept op verzoek
- MLW-23 - AI-concept als opdracht (de veeg en het bakje)
- MLW-24 - Een herinnering schrijven op Je wacht op
- MLW-25 - Het afsluitconcept bij een afgewezen offerte
- MLW-26 - De keuring en de context van een AI-concept
- MLW-27 - Schaduwmeting met een lichter model
- MLW-28 - De privétoets voor gesprekken

## Stand in v1

De automatische conceptronde staat achter `mail.concepten` (false); het afsluitconcept op het beleid `afwijzing` (schaduw); de schaduwmeting achter `mail.concepten.schaduw` (false). De rest staat aan.

## Wat anders moet dan in v1

- De afbakening besloot: de module gaat mee, maar anders, in het algemene portaal.
- De afbakening besloot: de weging en de concepten overlappen met de assistent die mail gaat organiseren (eis 8).
- knelpunt 3: Staat in het geheugen van het proces
- knelpunt 7: Privé is een woordenlijst plus het oordeel van het model
- knelpunt 8: Gedeeld dagbudget voor concepten
- knelpunt 11: Een AI-concept dat de keuring niet haalt, wordt niet opnieuw geprobeerd
- knelpunt 13: Een aanname in de agendamomenten
- knelpunt 19: De wachttijd in de conceptmeting telt meer dan de automatische ronde

## Hangt af van

Concepten en handtekeningen en De AI-aanroep en de dagbudgetten (deze module); Google Agenda voor de vrije momenten.

## Open vragen

Wat een agent zelf mag doen en waarvoor eerst een Ja nodig is, wordt later bepaald ([de assistent](../../../assistent.md)).
