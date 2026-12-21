# Feature: De toetsketen draaien

> **Status:** gepland
> **Milestone:** [m01-fundament](../m01-fundament.md)
> **Module in v1:** [toetsen-en-poorten](../../../../v1/modules/platform/toetsen-en-poorten/toetsen-en-poorten.md)
> **Portaal:** de kern eronder
> **Gecontroleerd tegen:** de ontleding van v1 op commit `32aa05d1` (20 december 2026)
> **Bronnen:** [afbakening platform](../../../afbakening/platform.md), [techniekkeuze](../../../techniekkeuze.md)

## Wat de gebruiker kan

Een ontwikkelaar draait de volle toetsketen of een deel ervan en kan hervatten op dezelfde commit. Er draait maar een keten tegelijk en de keten weigert een andere versie van Node. Per stap wordt de tijd vastgelegd en de traagste stappen worden getoond.

## Vervangt uit v1

- TPO-01 - De volle toetsketen draaien
- TPO-02 - Eén keten tegelijk: het toetsslot
- TPO-03 - De keten weigert een andere Node-versie
- TPO-04 - Een deel van de keten draaien (--vanaf en --alleen)
- TPO-05 - Hervatten op dezelfde commit (--hervat)
- TPO-06 - Tijd per stap vastleggen en de traagste stappen tonen

## Stand in v1

Staat aan.

## Wat anders moet dan in v1

- Gaat mee, maar anders: v2 krijgt de toetsen van de gekozen techniek; de poorten (geen onveilige SQL, een terugscript per migratie) blijven als regel (afbakening).
- knelpunt 10: De stappen staan in één regel van `package.json`
- knelpunt 11: Tien toetsbestanden staan niet als stap in de keten
- knelpunt 12: `npm run toets:keten` gaat om de runner heen
- knelpunt 13: Zonder git is de commit leeg en de werkmap schoon
- knelpunt 14: Het tijdenlog groeit
- knelpunt 15: Het toetsslot leunt op het proces-id
- knelpunt 17: Vier manieren om één tegelijk af te dwingen

## Hangt af van

Een eigen toetsdatabase per run; het pakket (server).

## Open vragen

Geen.
