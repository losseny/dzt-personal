# Feature: De voortgang van een project

> **Status:** gepland
> **Milestone:** [Milestone 9: Rond de projecten: documenten, uitvoering en verslagen](../m09-rond-projecten.md)
> **Module in v1:** [Project-uitvoering](../../../../v1/modules/werk/project-uitvoering/project-uitvoering.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Het vak Voortgang op de projectpagina toont de items van een project met een stand per item en tellingen per groep. Een beheerder koppelt een Google Sheet als bron of gebruikt de plekken uit Documentatie, werkt bij en maakt een status-PDF met een mailvoorstel; elke dag kan dat vanzelf. De klant ziet dezelfde items in Mijn DZT.

## Vervangt uit v1

- PUI-01 - Voortgang van een project lezen
- PUI-02 - De bron van Voortgang instellen
- PUI-03 - Bijwerken uit de sheet
- PUI-04 - De items uit Documentatie in plaats van de sheet
- PUI-05 - Status nu: status-PDF en mailvoorstel
- PUI-06 - De dagronde van Voortgang
- PUI-07 - Voortgang in Mijn DZT

## Stand in v1

Achter de flag `voortgang` (beginwaarde aan). De dagstatus staat per bron, met beginwaarde uit; er wordt niets verstuurd.

## Wat anders moet dan in v1

- De afbakening besloot: Project-uitvoering gaat mee zoals het is, in het algemene portaal.
- knelpunt 1: Drie manieren om de eigenaar te herkennen
- knelpunt 2: Verschillende sloten per onderdeel
- knelpunt 8: Afwijkende telling in het scherm van Voortgang
- knelpunt 11: Namen en adressen hard in de code

## Hangt af van

De projectpagina (Projecten, milestone 2), Plekken in de documentatie (Project-documenten), DZT Mail voor het mailvoorstel (milestone 13) en Mijn DZT (milestone 10).

## Open vragen

Geen.
