# Feature: Onderhoud en beveiliging in Mijn DZT

> **Status:** gepland
> **Milestone:** [m10-mijn-dzt](../m10-mijn-dzt.md)
> **Module in v1:** [klantportaal](../../../../v1/modules/klanten/klantportaal/klantportaal.md)
> **Portaal:** Mijn DZT
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening klanten](../../../afbakening/klanten.md); [drie portalen](../../../drie-portalen.md); [eisen](../../../eisen.md), eis 4

## Wat de gebruiker kan

Een klant ziet zijn Care-contract met uren, servicebeurten en rapporten, kiest hoe vaak het Care-rapport komt en ziet de open beveiligingsupdates.

## Vervangt uit v1

- KPO-16 - Maintenance: Care-contract, uren, servicebeurten en rapporten
- KPO-17 - Voorkeuren: hoe vaak het Care-rapport komt en de nieuwsbrief
- KPO-18 - Security: de open beveiligingsupdates

## Stand in v1

Achter de flag `klantportaal` (false). De keuze voor de nieuwsbrief staat niet op het scherm.

## Wat anders moet dan in v1

- Gaat mee, maar anders: dit is het portaal Mijn DZT, een eigen voorkant op dezelfde kern, van buiten bereikbaar, ook met on-prem (afbakening; besluit over de drie portalen).
- `knelpunt 12: Een route en kolom zonder scherm`

## Hangt af van

Mijn DZT openen; Care (contracten en rapporten); Beveiliging.

## Open vragen

Geen.
