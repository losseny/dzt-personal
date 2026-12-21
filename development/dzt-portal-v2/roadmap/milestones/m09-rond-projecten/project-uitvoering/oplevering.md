# Feature: Een project opleveren

> **Status:** gepland
> **Milestone:** [Milestone 9: Rond de projecten: documenten, uitvoering en verslagen](../m09-rond-projecten.md)
> **Module in v1:** [Project-uitvoering](../../../../v1/modules/werk/project-uitvoering/project-uitvoering.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Werk](../../../afbakening/werk.md)

## Wat de gebruiker kan

Bij een project met de oplevering aan loopt de collega de punten na (projecttaken, offerteregels en eigen punten), vult per punt een uitkomst en een opmerking in en laat de klant op het toestel tekenen. Het opleverrapport komt als PDF bij het project, met het extra werk uit het projectlog; er staat een mailvoorstel klaar. De eigenaar rondt af zonder handtekening of zet een oplevering weer open.

## Vervangt uit v1

- PUI-11 - De oplevering per project aan- of uitzetten
- PUI-12 - De opleverpagina lezen
- PUI-13 - Een punt invullen
- PUI-14 - Een eigen punt toevoegen
- PUI-15 - De algemene opmerking
- PUI-16 - Extra werk en gebeurtenissen in het rapport
- PUI-17 - Ondertekenen op het toestel
- PUI-18 - Afronden zonder handtekening
- PUI-19 - Het opleverrapport als PDF
- PUI-20 - Het projectrapport vanuit Documentatie
- PUI-21 - Heropenen
- PUI-22 - Mailvoorstel na tekenen of afronden

## Stand in v1

Per project aan of uit met een commando en achter de flag `werk` (beginwaarde uit). Afronden zonder handtekening en heropenen kan alleen de eigenaar.

## Wat anders moet dan in v1

- De afbakening besloot: Project-uitvoering gaat mee zoals het is, in het algemene portaal.
- knelpunt 1: Drie manieren om de eigenaar te herkennen
- knelpunt 2: Verschillende sloten per onderdeel
- knelpunt 5: Het akkoord verwijst niet naar zijn document
- knelpunt 6: Het opleverrapport kan dubbel in Reports komen
- knelpunt 7: Een leeg tekenvlak gaat soms door
- knelpunt 13: Twee plekken met dezelfde bedragfilter

## Hangt af van

De projectpagina, projecttaken en het projectlog (Projecten, milestone 2), het installatierapport (Project-documenten), offertes (Sales, milestone 11) en DZT Mail voor het mailvoorstel (milestone 13).

## Open vragen

Welke rol in v2 mag wat in v1 alleen de eigenaar mag (afronden zonder handtekening, heropenen).
