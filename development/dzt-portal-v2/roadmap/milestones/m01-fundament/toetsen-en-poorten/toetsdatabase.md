# Feature: Een eigen toetsdatabase per run

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [toetsen-en-poorten](../../../../v1/modules/platform/toetsen-en-poorten/toetsen-en-poorten.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [techniekkeuze](../../../techniekkeuze.md)

## Wat de gebruiker kan

Elke toetsrun krijgt een eigen database uit een blijvend toetscluster, gemaakt uit een sjabloon van gemigreerde databases. Oude toetsdatabases en sjablonen worden opgeruimd.

## Vervangt uit v1

- TPO-07 - Het blijvende toetscluster aanmaken en starten
- TPO-08 - Een eigen database per run
- TPO-09 - Het sjabloon van gemigreerde databases
- TPO-10 - Oude toetsdatabases en sjablonen opruimen

## Stand in v1

Staat aan; het sjabloon kan uit.

## Wat anders moet dan in v1

- Gaat mee, maar anders: v2 krijgt de toetsen van de gekozen techniek; de poorten (geen onveilige SQL, een terugscript per migratie) blijven als regel (afbakening).
- knelpunt 1: De toetsdatabase is aan Windows gebonden
- knelpunt 3: Het toetscluster heeft geen wachtwoord
- knelpunt 16: Code van de server die alleen voor toetsen bestaat
- knelpunt 17: Vier manieren om één tegelijk af te dwingen

## Hangt af van

Migraties (datamodel).

## Open vragen

Geen.
