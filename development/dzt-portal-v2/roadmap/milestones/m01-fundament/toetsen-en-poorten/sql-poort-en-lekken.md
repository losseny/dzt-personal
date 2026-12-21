# Feature: Poort op onveilige SQL en op lekken in afhankelijkheden

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [toetsen-en-poorten](../../../../v1/modules/platform/toetsen-en-poorten/toetsen-en-poorten.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md)

## Wat de gebruiker kan

De SQL-poort keurt invoegingen in SQL-tekst en weet wat een constante is. De bestaande invoegingen staan in een nulmeting. De poorten toetsen zichzelf en de keten controleert of een afhankelijkheid een kritiek lek heeft.

## Vervangt uit v1

- TPO-16 - SQL-poort: invoegingen in SQL-tekst keuren
- TPO-17 - SQL-poort: wat een constante is
- TPO-18 - SQL-poort: de nulmeting vastleggen
- TPO-19 - Zelftoets van de poorten
- TPO-20 - Controle op een kritiek lek in een afhankelijkheid

## Stand in v1

Staat aan.

## Wat anders moet dan in v1

- Gaat mee, maar anders: v2 krijgt de toetsen van de gekozen techniek; de poorten (geen onveilige SQL, een terugscript per migratie) blijven als regel (afbakening).
- knelpunt 6: De SQL-poort kijkt naar de schrijfwijze
- knelpunt 7: 204 bestaande invoegingen staan als toegestaan
- knelpunt 8: Vastleggen kent geen rem
- knelpunt 9: De ratel gaat niet vanzelf omlaag
- knelpunt 18: De poorten toetsen zichzelf bij elke import

## Hangt af van

De toetsketen.

## Open vragen

Geen.
