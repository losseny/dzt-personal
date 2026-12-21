# Feature: Een factuur naar de klant versturen

> **Status:** gepland
> **Milestone:** [Milestone 5: Facturen](../m05-facturen.md)
> **Module in v1:** [Facturen](../../../../v1/modules/geld/facturen/facturen.md)
> **Portaal:** algemeen
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening Geld](../../../afbakening/geld.md), [eis 1](../../../eisen.md), [eis 2](../../../eisen.md)

## Wat de gebruiker kan

De eigenaar zet een factuur of een pro forma als concept in de eigen gekoppelde Gmail, verstuurt vanuit de factuur en ziet met de mailcontrole of de factuur echt is verstuurd.

## Vervangt uit v1

- FAC-22 - Een factuur als concept in Gmail zetten
- FAC-23 - Een pro forma als concept in Gmail zetten
- FAC-24 - Versturen vanuit de factuur
- FAC-25 - De mailcontrole: is de factuur verstuurd?

## Stand in v1

Aan. Het concept in Gmail vraagt een gekoppelde Gmail; versturen vanuit de factuur hangt af van de stand van versturen in de module Mail; de taak van de mailcontrole draait alleen zonder `UREN_PG`.

## Wat anders moet dan in v1

- De afbakening besloot: Facturen gaat mee zoals het is, in het algemene portaal. Besloten is ook dat Facturen een kernmodule is (Losseny, 21 december 2026).

## Hangt af van

De mail (Milestone 13: Mail): de Gmail-koppeling, de concepten en het versturen.

## Open vragen

Geen.
