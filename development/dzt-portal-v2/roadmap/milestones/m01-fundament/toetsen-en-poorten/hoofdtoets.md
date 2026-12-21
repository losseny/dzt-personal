# Feature: De hoofdtoets

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [toetsen-en-poorten](../../../../v1/modules/platform/toetsen-en-poorten/toetsen-en-poorten.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [techniekkeuze](../../../techniekkeuze.md)

## Wat de gebruiker kan

Een ontwikkelaar draait de hoofdtoets die het gedrag over de modules heen toetst, in blokken, of draait een toets los.

## Vervangt uit v1

- TPO-21 - De hoofdtoets: opzet
- TPO-22 - De hoofdtoets: de blokken
- TPO-23 - Eén toets los draaien

## Stand in v1

Staat aan.

## Wat anders moet dan in v1

- Gaat mee, maar anders: v2 krijgt de toetsen van de gekozen techniek; de poorten (geen onveilige SQL, een terugscript per migratie) blijven als regel (afbakening).
- knelpunt 2: De hoofdtoets is één script van 3108 regels over veel modules
- knelpunt 16: Code van de server die alleen voor toetsen bestaat
- knelpunt 19: Namen en adressen in toetsgegevens en in een nulmeting

## Hangt af van

Een eigen toetsdatabase per run; de toetsketen.

## Open vragen

Geen.
