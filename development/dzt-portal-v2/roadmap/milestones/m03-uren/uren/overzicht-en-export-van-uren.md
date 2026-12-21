# Feature: Overzicht, tarieven, export en import van uren

> **Status:** gepland
> **Milestone:** [Milestone 3: Uren](../m03-uren.md)
> **Module in v1:** [Uren](../../../../v1/modules/uren-en-reizen/uren/uren.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Uren en reizen](../../../afbakening/uren-en-reizen.md)

## Wat de gebruiker kan

Een medewerker ziet een rapport van zijn eigen uren; een manager, finance of admin ziet het overzicht van iedereen, downloadt het als CSV en exporteert de uren per project. De eigenaar zet de tarieven per uur. Wie het recht heeft, importeert uren uit CSV of Excel.

## Vervangt uit v1

- URN-13 - Tarieven per uur
- URN-14 - Overzicht van uren en CSV
- URN-16 - Uren importeren uit CSV of Excel
- URN-37 - Rapport in de Uren-app
- URN-38 - Uren per project exporteren

## Stand in v1

Alles staat aan. De schermen in Command voor het overzicht en de import zijn doorgestuurd; het rapport in de Uren-app en de export per project zijn in gebruik.

## Wat anders moet dan in v1

- De afbakening besloot: Uren gaat mee, maar anders. V1 heeft twee schermen met verschillende mogelijkheden voor hetzelfde uur; v2 krijgt er één. Uren is een kernmodule.
- knelpunt 15: Een regel zonder tarief bij goedkeuren

## Hangt af van

Uren vastleggen en de weekroute (deze milestone). Ritten en reiskosten levert de km-vergoeding in het rapport (Milestone 8).

## Open vragen

Geen.
