# Feature: Het seizoen: punten, ranglijst en beloning

> **Status:** gepland
> **Milestone:** [Milestone 16: Team en leren](../m16-team-en-leren.md)
> **Module in v1:** [Profiel en team](../../../../v1/modules/schil-en-home/profiel-en-team/profiel-en-team.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Schil en Home](../../../afbakening/schil-en-home.md)

## Wat de gebruiker kan

Het team ziet de stand van het seizoen als ranglijst, met punten uit een vaste telling. De eigenaar kiest de beloning van het seizoen. De moeilijkheid van een ticket wordt door het model geschat en kan worden aangepast. Elke week komt er een seizoensmelding per push.

## Vervangt uit v1

- PRF-25 - De stand van het seizoen: de ranglijst
- PRF-26 - De puntentelling: de view seizoen_punt
- PRF-27 - De beloning van het seizoen kiezen
- PRF-28 - De moeilijkheid van een ticket aanpassen
- PRF-29 - De moeilijkheid schatten door het model
- PRF-30 - De wekelijkse seizoensmelding per push

## Stand in v1

De ranglijst, de telling, de beloning en het aanpassen van de moeilijkheid staan aan; voor de schatting door het model is geen flag gevonden. De wekelijkse melding draait in de schaduw: `seizoen.push` false, `seizoen.push.schaduw` true.

## Wat anders moet dan in v1

- De afbakening besloot: punten en seizoen komt later en is geen kern.
- knelpunt 8: De punten hangen aan het moment van kijken
- knelpunt 9: Het model bepaalt punten zonder tussenstap
- knelpunt 10: Een feestdag telt als werkdag voor de weekpunten
- knelpunt 11: De uitleg op het scherm staat los van de telling
- knelpunt 12: Geen audit op een deel van de wijzigingen
- knelpunt 13: De seizoensmelding probeert het één keer
- knelpunt 19: Eén route met vijf handelingen

## Hangt af van

Service voor de tickets (Milestone 4), Uren voor de weekpunten (Milestone 3), de pushmeldingen (Milestone 6).

## Open vragen

Geen.
