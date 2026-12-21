# Feature: Het licentieoverzicht en de afloop van Care Plus

> **Status:** gepland
> **Milestone:** [Milestone 9: Rond de projecten: documenten, uitvoering en verslagen](../m09-rond-projecten.md)
> **Module in v1:** [Project-uitvoering](../../../../v1/modules/werk/project-uitvoering/project-uitvoering.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

De eigenaar ziet per SLC de klant, het project, het product en Care Plus met een kleur, legt een licentie met de hand vast en importeert licenties uit een plan. De projectpagina toont de licenties van het project. Voor de afloop van Care Plus komen een herinnering in het belletje en een mail.

## Vervangt uit v1

- PUI-45 - Het licentieoverzicht
- PUI-46 - Een licentie met de hand vastleggen
- PUI-47 - Licenties en Care Plus op de projectpagina
- PUI-48 - Herinnering in de inbox bij afloop
- PUI-49 - De afloopmail aan de eigenaar
- PUI-52 - Licenties importeren uit een plan

## Stand in v1

Overzicht en met de hand vastleggen alleen voor de eigenaar; de afloopmail achter de flag `licentie.mail` (beginwaarde aan); de import is een commando.

## Wat anders moet dan in v1

- De afbakening besloot: Project-uitvoering gaat mee zoals het is, in het algemene portaal.
- knelpunt 1: Drie manieren om de eigenaar te herkennen
- knelpunt 12: De import uit een plan zet geen bron

## Hangt af van

Licenties uit de mail lezen en koppelen (deze module), de projectpagina (Projecten, milestone 2) en de meldingen in het belletje (milestone 6).

## Open vragen

Welke rol in v2 mag het licentieoverzicht zien en licenties vastleggen; in v1 alleen de eigenaar.
