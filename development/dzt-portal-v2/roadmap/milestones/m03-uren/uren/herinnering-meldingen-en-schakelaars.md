# Feature: Herinnering, meldingen en schakelaars

> **Status:** gepland
> **Milestone:** [Milestone 3: Uren](../m03-uren.md)
> **Module in v1:** [Uren](../../../../v1/modules/uren-en-reizen/uren/uren.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker krijgt een herinnering als hij een werkdag niet heeft gevuld en zet meldingen per toestel aan of uit. Een beheerder zet de schakelaars van Uren op de server.

## Vervangt uit v1

- URN-39 - Herinnering bij een lege dag
- URN-40 - Meldingen per toestel aan- en uitzetten
- URN-46 - De schakelaars van Uren zetten op de server

## Stand in v1

De herinnering bij een lege dag draait in de schaduw (flag `uren.herinnering` uit). Meldingen per toestel en de schakelaars staan aan.

## Wat anders moet dan in v1

- De afbakening besloot: Uren gaat mee, maar anders. V1 heeft twee schermen met verschillende mogelijkheden voor hetzelfde uur; v2 krijgt er één. Uren is een kernmodule.
- knelpunt 12: Dezelfde regel op meerdere plekken
- knelpunt 16: De herinnering probeert het één keer

## Hangt af van

Het pushsysteem; Verlof voor het overslaan van een vakantiedag (Milestone 8).

## Open vragen

Geen.
