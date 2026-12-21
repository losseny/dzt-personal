# Feature: Een week indienen en laten goedkeuren

> **Status:** gepland
> **Milestone:** [Milestone 3: Uren](../m03-uren.md)
> **Module in v1:** [Uren](../../../../v1/modules/uren-en-reizen/uren/uren.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker dient zijn week in en kan hem intrekken zolang hij niet beoordeeld is. Een beoordelaar ziet de ingediende weken, keurt goed of stuurt terug met een opmerking; de medewerker krijgt daar een melding van. Na goedkeuren ligt een regel vast en kan alleen een correctieregel erbij. Medewerker; beoordelaar (manager, techlead, admin, de eigenaar en de keurder van een stagiair).

## Vervangt uit v1

- URN-06 - Weekstatus en weekoverzicht lezen
- URN-07 - Een week indienen
- URN-08 - Een week intrekken of terugsturen
- URN-09 - Een week goedkeuren
- URN-10 - Melding bij een beoordeelde week
- URN-11 - Een goedgekeurde regel corrigeren
- URN-15 - Beoordelen: de lijst van ingediende weken

## Stand in v1

De weekroute staat aan. Het scherm voor corrigeren en de lijst Beoordelen in Command zijn doorgestuurd.

## Wat anders moet dan in v1

- De afbakening besloot: Uren gaat mee, maar anders. V1 heeft twee schermen met verschillende mogelijkheden voor hetzelfde uur; v2 krijgt er één. Uren is een kernmodule.
- knelpunt 12: Dezelfde regel op meerdere plekken
- knelpunt 14: Twee totalen voor een week
- knelpunt 15: Een regel zonder tarief bij goedkeuren

## Hangt af van

Uren vastleggen (deze milestone). Facturen gebruikt de goedgekeurde uren; een uur op een factuur is niet meer te corrigeren (Milestone 5).

## Open vragen

Geen.
