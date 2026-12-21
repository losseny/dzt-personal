# Feature: De gegevens van de kernmodules verhuizen van v1 naar v2

> **Status:** gepland
> **Milestone:** [m07-overname-kern](../m07-overname-kern.md)
> **Module in v1:** geen, nieuw werk
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [de overgang](../../../overgang.md); [de database](../../../opbouw/database.md)
> **Geschreven door:** Claude, 21 december 2026 (voorstel)

## Wat de gebruiker kan

Een beheerder zet de gegevens van een kernmodule één keer over van de database van v1 naar het datamodel van v2. De stap is te herhalen en na te tellen: na afloop is te zien hoeveel er is overgezet en wat niet paste.

## Wat anders moet dan in v1

- Besloten: v2 krijgt een eigen datamodel en de gegevens verhuizen per module één keer ([de overgang](../../../overgang.md), besluit 1).
- De gegevens uit Harvest en het archief van Notion verhuizen mee en blijven leesbaar ([de afbakening](../../../afbakening/afbakening.md), vraag 3).

## Hangt af van

De milestones 1 tot en met 6: de kernmodules moeten in v2 bestaan.

## Open vragen

- In welke volgorde gaan de kernmodules over?
- Wat gebeurt er met gegevens die niet in het nieuwe datamodel passen?
