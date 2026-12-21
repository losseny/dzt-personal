# Feature: Klantgegevens bijhouden

> **Status:** gepland
> **Milestone:** [m02-klanten-en-projecten](../m02-klanten-en-projecten.md)
> **Module in v1:** [klanten](../../../../v1/modules/klanten/klanten/klanten.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md)

## Wat de gebruiker kan

Een beheerder maakt een klant aan, wijzigt klant- en factuurgegevens, houdt het profiel en de contactpersonen bij, vinkt het technisch contact aan en voegt twee klanten samen.

## Vervangt uit v1

- KLA-13 - Klantprofiel bijwerken
- KLA-14 - Contactpersoon toevoegen, bijwerken of weghalen
- KLA-15 - Technisch contact aanvinken
- KLA-16 - Een klant aanmaken
- KLA-17 - Klantgegevens en factuurgegevens wijzigen
- KLA-18 - Klanten samenvoegen

## Stand in v1

Aanmaken, wijzigen en samenvoegen staan aan. Profiel, contactpersonen en technisch contact bewaren staan achter `crm.postgres` (false); voor profiel en contactpersonen is er geen scherm.

## Wat anders moet dan in v1

- Gaat mee zoals het is; klanten is een kernmodule die bijna elke module leest (afbakening).
- `knelpunt 3: Drie plekken voor hetzelfde profiel`
- `knelpunt 4: De velden in de vorm van Notion`
- `knelpunt 12: Rechten met een andere naam`
- `knelpunt 15: Klantgegevens zonder invulscherm`

## Hangt af van

De overstap van de klantgegevens (waar profiel en contactpersonen staan); Projecten voor samenvoegen; Beveiliging gebruikt het technisch contact.

## Open vragen

Geen.
