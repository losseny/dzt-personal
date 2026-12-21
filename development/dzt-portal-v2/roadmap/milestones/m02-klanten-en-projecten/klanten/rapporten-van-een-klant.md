# Feature: Rapporten van een klant

> **Status:** gepland
> **Milestone:** [m02-klanten-en-projecten](../m02-klanten-en-projecten.md)
> **Module in v1:** [klanten](../../../../v1/modules/klanten/klanten/klanten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

Een teamlid leest en opent de rapporten van een klant; de eigenaar voegt ze toe, verwijdert ze en bepaalt het zicht. Een rapport kan als webpagina worden bewerkt, waarna er een nieuwe PDF komt. Vertrouwelijke rapporten zijn alleen voor de eigenaar en de projectleider.

## Vervangt uit v1

- KLA-19 - Rapporten van een klant lezen
- KLA-20 - Rapport toevoegen
- KLA-21 - Rapport-PDF openen
- KLA-22 - Rapport verwijderen
- KLA-23 - Zicht van een rapport
- KLA-24 - Rapport openen via de klantkaart van het team
- KLA-25 - Rapport bewerken als webpagina

## Stand in v1

Lezen, toevoegen, de PDF openen, verwijderen en het zicht staan aan; voor lezen via de route is geen scherm gevonden. Openen via de klantkaart van het team en bewerken als webpagina staan achter de flag `werk` (false).

## Wat anders moet dan in v1

- Gaat mee zoals het is; klanten is een kernmodule die bijna elke module leest (afbakening).
- `knelpunt 8: Rapporten verwijderen is definitief en neemt versies mee`
- `knelpunt 9: Twee wegen om het zicht te zetten`
- `knelpunt 10: De HTML van een rapport wordt gekeurd met een verbodslijst`
- `knelpunt 11: De PDF wordt gemaakt vóór de controle op de versie`
- `knelpunt 13: Een regel twee keer`
- `knelpunt 14: Een route zonder scherm`

## Hangt af van

De klantkaart; Klantportaal (de webpagina van een rapport en wat de klant ziet); Facturen (de PDF); Care, Oplevering, Pakbon en Verslag verwijzen naar rapporten.

## Open vragen

Geen.
