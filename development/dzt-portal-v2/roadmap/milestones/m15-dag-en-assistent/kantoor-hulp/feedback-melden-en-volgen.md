# Feature: Feedback geven en de eigen meldingen volgen

> **Status:** gepland
> **Milestone:** [Milestone 15: De dag, het Kantoor en de assistent](../m15-dag-en-assistent.md)
> **Module in v1:** [Kantoor-hulp](../../../../v1/modules/command-kantoor-en-assistent/kantoor-hulp/kantoor-hulp.md)
> **Portaal:** ontwikkeling
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Command, Kantoor en assistent](../../../afbakening/command-kantoor-en-assistent.md)

## Wat de gebruiker kan

Elke gebruiker doet een melding, ook via de knop Feedback geven van de Uren-app, met een screenshot als dat er is. Het model deelt de melding in. De gebruiker leest de eigen meldingen met hun voortgang, doet de check-in van de week en beantwoordt vragen van de feedbackronde.

## Vervangt uit v1

- KTH-19 - Een melding doen
- KTH-20 - De knop Feedback geven van de Uren-app
- KTH-21 - Indeling van een melding door het model
- KTH-23 - Eigen meldingen en check-in lezen
- KTH-24 - De check-in van de week
- KTH-27 - Antwoorden op een vraag van de feedbackronde
- KTH-28 - Het screenshot van een melding openen
- KTH-29 - De voortgang van een melding

## Stand in v1

Aan; geen scherm stuurt een screenshot mee.

## Wat anders moet dan in v1

- De afbakening besloot: Kantoor-hulp wordt samengevoegd. De onderdelen worden verdeeld over Sales, het ontwikkelportaal en Home.
- Dit onderdeel gaat in v2 bij het ontwikkelportaal horen (afbakening; milestone 18).
- knelpunt 11: De oude knop van de Uren-app is niet idempotent
- knelpunt 12: De check-in kent zijn venster alleen op het scherm
- knelpunt 13: Screenshot zonder scherm
- knelpunt 15: De indeling probeert één keer

## Hangt af van

De schil van het portaal (de knop Feedback en Mijn meldingen), Uren (de oude knop) en het belletje van de inbox.

## Open vragen

Geen.
