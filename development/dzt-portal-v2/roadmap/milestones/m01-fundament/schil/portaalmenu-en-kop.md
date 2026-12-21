# Feature: Het portaalmenu en de kop

> **Status:** gepland
> **Milestone:** [Milestone 1: Het fundament](../m01-fundament.md)
> **Module in v1:** [Schil](../../../../v1/modules/schil-en-home/schil/schil.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md), [de drie portalen](../../../drie-portalen.md)

## Wat de gebruiker kan

Een gebruiker ziet in het menu alleen de modules die hij mag, in groepen die in- en uitklappen en doorgaan naar de Home van de sectie, met tellers bij Mail en Chat. Elk scherm heeft dezelfde kop met de avatar rechtsboven (Profiel, Instellingen, Feedback), een inklapbaar menu op de computer en een sectiemenu per scherm. Op de oude adressen staat een link naar het portaal.

## Vervangt uit v1

- SCH-11 - Het portaalmenu: de modules die je mag, boven de schermen van elke schil
- SCH-12 - Groepen in het menu: in- en uitklappen en door naar de Home van de sectie
- SCH-13 - De secties voor de Home per sectie (`dztSecties`)
- SCH-14 - Tellers bij Mail en Chat in het menu
- SCH-18 - Overal dezelfde kop: DZT Portaal, zonder Naar Command
- SCH-19 - Je avatar rechtsboven met Profiel, Instellingen en Feedback
- SCH-20 - Inklapbaar menu op de computer
- SCH-21 - Het sectiemenu: streepjes per sectie van het scherm
- SCH-22 - Link naar het portaal op de oude adressen
- SCH-23 - Command één keer herladen bij een leeg scherm

## Stand in v1

Alles staat aan, het meeste alleen op het portaal. De link naar het portaal staat alleen op de vier oude adressen; het herladen bij een leeg scherm alleen in Command.

## Wat anders moet dan in v1

- De afbakening besloot: de schil gaat mee, maar anders. In v2 krijgt elk van de drie portalen een eigen schil op gedeelde bouwstenen.
- knelpunt 2: Het portaalblok is één functie van 641 regels (telling)
- knelpunt 3: Wie wat ziet staat op twee plekken
- knelpunt 4: Een menuregel is ongemerkt commentaar geworden
- knelpunt 7: Hosts en namen hard in het script
- knelpunt 8: Namen die niet meer kloppen met wat ze doen
- knelpunt 9: Veel luisteraars en klokken per open tabblad

## Hangt af van

Identiteit met rollen en rechten (deze milestone); de Home per sectie (Milestone 6).

## Open vragen

Geen.
