# Feature: De conceptenstapel

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-weging en concepten](../../../../v1/modules/mail-en-communicatie/mail-weging-en-concepten/mail-weging-en-concepten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md)

## Wat de gebruiker kan

Een gebruiker ziet zijn concepten op een stapel, in Command en in het portaal. Hij verbergt een concept of toont het weer, laat het herschrijven met Pas aan en bewaart de nieuwe tekst in het Gmail-concept. Bij een gesprek opent hij het concept. De eigenaar ruimt oude systeemconcepten in Gmail op.

## Vervangt uit v1

- MLW-29 - De conceptenstapel lezen
- MLW-30 - Een concept verbergen en weer tonen
- MLW-31 - Pas aan: een concept laten herschrijven
- MLW-32 - Pas aan: de nieuwe tekst bewaren in het Gmail-concept
- MLW-33 - Het concept bij een gesprek vinden (Open concept)
- MLW-34 - Oude systeemconcepten in Gmail
- MLW-44 - Concepten en het opstelscherm in Command
- MLW-45 - Concepten in het portaal

## Stand in v1

Aan; oude systeemconcepten alleen voor de eigenaar. De schermen in Command zijn doorgestuurd; Concepten in het portaal staat aan voor wie `command` heeft en is een scherm van de module home.

## Wat anders moet dan in v1

- De afbakening besloot: de module gaat mee, maar anders, in het algemene portaal.
- knelpunt 1: Geen eigen routes; de module zit verspreid over de facade
- knelpunt 8: Gedeeld dagbudget voor concepten
- knelpunt 14: Al beantwoord wordt afgeleid uit de tijd van het laatste eigen bericht

## Hangt af van

Concepten en handtekeningen en Concepten met AI (deze module); Concepten en de Gmail-koppeling per persoon (mail-kern).

## Open vragen

Geen.
