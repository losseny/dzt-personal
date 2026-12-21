# Feature: Stille kansen opvolgen

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [kansen](../../../../v1/modules/sales/kansen/kansen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

De eigenaar ziet in Opvolgen de kansen waar het stil is. Hij wijzigt daar de fase, zet een volgende stap, zet de vaste opvolgmail als concept in Gmail of vraagt een AI-voorstel voor een opvolgmail. Er wordt nooit verstuurd.

## Vervangt uit v1

- KNS-11 - AI-voorstel voor een opvolgmail
- KNS-26 - Opvolgen: de lijst van stille kansen
- KNS-27 - De fase van een kans wijzigen via Opvolgen
- KNS-28 - Een volgende stap zetten via Opvolgen
- KNS-29 - De vaste opvolgmail als concept in Gmail

## Stand in v1

Opvolgen staat achter de flag `cc.opvolgen` (false) en het scherm in Command wordt doorgestuurd; het AI-voorstel staat achter de flag `salesapp` (false).

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 1: Drie poorten voor dezelfde kans`
- `knelpunt 2: Twee regels voor dezelfde vervolgactie`
- `knelpunt 3: Dezelfde drempels op meer plekken`
- `knelpunt 4: Notion in teksten en namen terwijl de bron de database is`
- `knelpunt 5: Namen en vaste waarden in de code`
- `` knelpunt 8: Het AI-voorstel schrijft buiten `c` ``
- `knelpunt 11: Velden zonder plek in het scherm`
- `knelpunt 13: Twee tellingen van "laatste contact"`
- `knelpunt 14: De Command-kopie van Opvolgen bestaat naast Sales`

## Hangt af van

Kansen beheren; Mail (concepten en de adreskeuring); Offertes (de nieuwste offerte per kans); Klanten (het laatste mailcontact).

## Open vragen

Geen.
