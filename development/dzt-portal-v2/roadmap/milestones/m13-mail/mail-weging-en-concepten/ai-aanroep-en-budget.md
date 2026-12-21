# Feature: De AI-aanroep en de dagbudgetten

> **Status:** gepland
> **Milestone:** [Milestone 13: Mail](../m13-mail.md)
> **Module in v1:** [Mail-weging en concepten](../../../../v1/modules/mail-en-communicatie/mail-weging-en-concepten/mail-weging-en-concepten.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Mail en communicatie](../../../afbakening/mail-en-communicatie.md); [eisen](../../../eisen.md), eis 8; [de assistent](../../../assistent.md)

## Wat de gebruiker kan

De denk-taken van het portaal roepen het model via één centrale aanroep aan. Een beheerder ziet en bewaakt de dagbudgetten en de pauze van de denk-taken.

## Vervangt uit v1

- MLW-07 - De centrale AI-aanroep (`vraagClaudeCli`)
- MLW-08 - Dagbudgetten en pauze van de denk-taken

## Stand in v1

Beide staan aan. De centrale AI-aanroep wordt ook gebruikt door groei, learning, kantoor, werk en de salesapp.

## Wat anders moet dan in v1

- De afbakening besloot: de module gaat mee, maar anders, in het algemene portaal.
- De afbakening besloot: de weging en de concepten overlappen met de assistent die mail gaat organiseren (eis 8).
- knelpunt 2: De centrale AI-aanroep staat in het bestand van de weging
- knelpunt 3: Staat in het geheugen van het proces
- knelpunt 8: Gedeeld dagbudget voor concepten

## Hangt af van

De AI-infrastructuur (de route naar het model, het privacyfilter, het tellen van modelgebruik).

## Open vragen

Of de centrale AI-aanroep in v2 bij deze module hoort of bij de kern van het platform, omdat veel andere modules hem gebruiken.
