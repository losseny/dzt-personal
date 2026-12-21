# Feature: Acquisitie van leads met de weekwachtrij en de kennisbank

> **Status:** gepland
> **Milestone:** [m11-sales](../m11-sales.md)
> **Module in v1:** [kansen](../../../../v1/modules/sales/kansen/kansen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening sales](../../../afbakening/sales.md)

## Wat de gebruiker kan

De eigenaar volgt de reis van lead tot klant. Hij werkt een weekwachtrij af met score en capaciteit, legt per lead fit en signaal vast of meldt een lead af. In de kennisbank houdt hij feiten met bron en bewijs in cases bij.

## Vervangt uit v1

- KNS-31 - De reis van lead tot klant
- KNS-32 - De weekwachtrij met score en capaciteit
- KNS-33 - Fit en signaal van een lead vastleggen, of afmelden
- KNS-34 - Kennisbank: feiten met bron
- KNS-35 - Kennisbank: bewijs (cases)

## Stand in v1

Alles staat achter de flag `salesapp` (false); alleen de eigenaar.

## Wat anders moet dan in v1

- Gaat mee zoals het is, in het algemene portaal (afbakening).
- `knelpunt 1: Drie poorten voor dezelfde kans`
- `knelpunt 3: Dezelfde drempels op meer plekken`
- `knelpunt 4: Notion in teksten en namen terwijl de bron de database is`
- `knelpunt 12: Kolommen zonder gebruik in de gelezen code`
- `knelpunt 15: Leads die niet goedgekeurd worden, blijven in de wachtrij`

## Hangt af van

Kantoor (de LinkedIn-leads); Kansen beheren.

## Open vragen

Geen.
